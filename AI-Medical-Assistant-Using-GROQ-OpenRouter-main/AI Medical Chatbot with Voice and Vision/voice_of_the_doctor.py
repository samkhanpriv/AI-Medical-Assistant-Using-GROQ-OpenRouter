# import os
# import platform
# import subprocess
# from gtts import gTTS

# def text_to_speech(input_text, output_filepath="doctor_greeting_testing.wav", speed=1.25):
#     language = 'en'
#     temp_mp3 = "temp_audio.mp3"

#     # Step 1: Save TTS as MP3
#     tts = gTTS(text=input_text, lang=language, slow=False)
#     tts.save(temp_mp3)

#     # Step 2: Convert MP3 → WAV with speed adjustment using ffmpeg (preserves pitch)
#     command = [
#         r"C:\ffmpeg\bin\ffmpeg.exe", "-y", "-i", temp_mp3,
#         "-filter:a", f"atempo={speed}",  # playback speed without pitch change
#         output_filepath
#     ]
#     subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

#     # Step 3: Play WAV (Windows only)
#     if platform.system() == "Windows":
#         subprocess.run(['powershell', '-c',
#                         f'(New-Object Media.SoundPlayer "{output_filepath}").PlaySync();'])

#     os.remove(temp_mp3)  # clean temp file

# # Example
# input_text = "Hello, I am your AI medical Assistant. How can I help you today?"
# text_to_speech(input_text, speed=1.25)

# voice_of_the_doctor.py

import os
import platform
import subprocess
from gtts import gTTS

def text_to_speech(input_text, output_filepath="doctor_greeting_testing.wav", speed=1.20):
    language = 'en'
    temp_mp3 = "temp_audio.mp3"

    # Step 1: Save TTS as MP3
    tts = gTTS(text=input_text, lang=language, slow=False)
    tts.save(temp_mp3)

    # Step 2: Convert MP3 → WAV with speed adjustment using ffmpeg (preserves pitch)
    command = [
        r"C:\ffmpeg\bin\ffmpeg.exe", "-y", "-i", temp_mp3,
        "-filter:a", f"atempo={speed}",
        output_filepath
    ]
    subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # Step 3: Play WAV (Windows only)
    if platform.system() == "Windows":
        subprocess.run(['powershell', '-c',
                        f'(New-Object Media.SoundPlayer "{output_filepath}").PlaySync();'])

    os.remove(temp_mp3)  # clean temp file

# Only for standalone testing
if __name__ == "__main__":
    input_text = "Hello, I am your AI medical Assistant. How can I help you today?"
    text_to_speech(input_text, speed=1.20)

