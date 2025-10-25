
# gradio.py

from doctorBrain import encode_image, analyze_image_with_query
from voice_of_the_patient import transcribe_with_groq
from voice_of_the_doctor import text_to_speech

import os
from dotenv import load_dotenv
load_dotenv()

import gradio as gr 

system_prompt = """
You have to act as a medical doctor, I know you are an AI model but you have to answer as a real doctor as a learning 
purpose.
What's in this image?. Do you find anything wrong with it medically?
If you make a differential, suggest some remedies for them. Do not add any numbers or special characters in
your response. Keep it simple and easy to understand. Your response should be in one long paragraph.
Also, always answer as if you are answering to a real person.
Do not say "In the Image I see" but say "With what I see, I think you have...."
Do not respond as an AI model or chatbot in markdown, your answer should mimic that of an actual doctor not an AI bot.
Keep your answer concise (Max 2-3 sentences). No Conclusions, start your answer right away Please.
"""

def process_input(audio_filepath, image_filepath):
    speech_to_text_output = transcribe_with_groq(
        GROQ_API_KEY=os.getenv("GROQ_API_KEY"),
        audio_filepath=audio_filepath,
        stt_model="whisper-large-v3"
    )

    if image_filepath:
        doctor_response = analyze_image_with_query(
            query=system_prompt + " " + speech_to_text_output,
            encode_image=encode_image(image_filepath),
            model="meta-llama/llama-3.2-90b-vision-instruct"
        )
    else:
        doctor_response = "No image provided for the analysis"

    voice_of_doctor = text_to_speech(
        doctor_response,
        "Temp.wav",
        speed=1.20
    )

    return speech_to_text_output, doctor_response, "Temp.wav"

# Creating the interface
iface = gr.Interface(
    fn=process_input,
    inputs=[
        gr.Audio(sources="microphone", type="filepath"),
        gr.Image(type="filepath")
    ],
    outputs=[
        gr.Textbox(label="Speech to Text"),
        gr.Textbox(label="AI Doctor Response"),
        gr.Audio(label="Doctor's Voice")
    ],
    title="AI Medical Assistant by Muhammad Sameer"
)

if __name__ == "__main__":
    iface.launch(debug=True, share=True)




