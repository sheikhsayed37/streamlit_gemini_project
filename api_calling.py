from google import genai
import os
from dotenv import load_dotenv
from gtts import gTTS
import io

# loading the environment variable
load_dotenv()

my_api_key=os.getenv("GOOGLE_API_KEY")

#initializing client(link build korbe)
client=genai.Client(api_key=my_api_key)

#note genarator
def note_genarator(images):
    prompt=""" summerize the images in not format at maximum 100 words
    make sure the necessay markdown to differentiate different section dont use circle or disc as a point """
    response=client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images,prompt]
    )
    return response.text

def audio_transcription(text):
   
    speech= gTTS(text,lang="en",slow=False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer

def quize_genarator(image,difficulty):
    prompt=f"generate 3 quizzes based on the {difficulty}.make sure to add markdown to differtiate the options and also show the right answer"
    response=client.models.generate_content(

        model="gemini-3-flash-preview",
        contents=[image,prompt]
    )
    return response.text