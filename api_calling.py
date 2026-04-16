from google import genai
from dotenv import load_dotenv
import os
from gtts import gTTS
import io

#loading the environment variables from .env file
load_dotenv()
my_api_key = os.getenv('GEMINI_API_KEY')

# Initialize the Gemini API client
client = genai.Client(api_key = my_api_key)

# note generation function
def note_generator(images):
    prompt = """Review the uploaded images and write a concise note-style summary in 100 words or less. 
    Use markdown headings and bullet points to separate sections clearly. 
    Ensure the summary is organized, easy to read, and focused on the main content of the images."""
    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents = [images, prompt]
    )
    return response.text


def audio_transcription(text):
    speech = gTTS(text, lang = 'en', slow = False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer

def quiz_generator(images, difficulty):
    prompt = f"""Based on the uploaded images, create three quiz questions at the {difficulty} difficulty level.
    Provide each question with four answer choices.
    Include a separate "Answers:" section at the end that lists the correct answer for each question.
    Use markdown formatting so the questions and answer options are easy to distinguish."""
    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents = [images, prompt]
    )
    return response.text