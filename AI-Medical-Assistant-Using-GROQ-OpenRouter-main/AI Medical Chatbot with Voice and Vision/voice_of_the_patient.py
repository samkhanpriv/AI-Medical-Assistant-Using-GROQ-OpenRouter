# voice_of_the_patient.py

# Step 1: Setup Audio recorder
import logging
import speech_recognition as sr
from pydub import AudioSegment
from io import BytesIO
from pydub.utils import which   

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Point to your FFmpeg binaries
AudioSegment.converter = which("ffmpeg") or r"C:\ffmpeg\bin\ffmpeg.exe"
AudioSegment.ffprobe = which("ffprobe") or r"C:\ffmpeg\bin\ffprobe.exe"

def record_audio(file_path, timeout=20, phrase_time_limit=25):
    """
    Record audio from the microphone and save it as an MP3 file.
    """
    recognizer = sr.Recognizer()
    
    try:
        with sr.Microphone() as source:
            logging.info("Adjusting for ambient noise...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            logging.info("Start speaking now...")

            audio_data = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            logging.info("Recording complete.")

            wav_data = audio_data.get_wav_data()
            audio_segment = AudioSegment.from_wav(BytesIO(wav_data))
            audio_segment.export(file_path, format="mp3", bitrate="128k")

            logging.info(f"Audio saved to {file_path}")

    except sr.WaitTimeoutError:
        logging.error("Listening timed out while waiting for phrase to start.")
    except Exception as e:
        logging.error(f"An error occurred: {e}")

# Step 2: Setup Speech to text – STT – model for transcription
import os
from groq import Groq
from dotenv import load_dotenv
load_dotenv()  

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
stt_model = "whisper-large-v3"

def transcribe_with_groq(stt_model, audio_filepath, GROQ_API_KEY):
    client = Groq(api_key=GROQ_API_KEY)
    with open(audio_filepath, "rb") as audio_file:
        transcription = client.audio.transcriptions.create(
            model=stt_model,
            file=audio_file,
            language="en"
        )
    return transcription.text

# Only for standalone testing
if __name__ == "__main__":
    audio_filepath = "voice_test_for_patient.mp3"
    record_audio(file_path=audio_filepath)
    print(transcribe_with_groq(stt_model, audio_filepath, GROQ_API_KEY))
