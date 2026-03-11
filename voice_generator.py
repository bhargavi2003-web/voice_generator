import gtts import gTTS
from IPython.display import Audio
text = """hi hello, Welcome to my Python project. This program converts text into speech using Google Text to Speech.
and Technologies Used are Python ,gTTS (Google Text-to-Speech) and IPython Display   , The workflow of this project is 
The user enters text in the Python script.
The gTTS library converts the text into speech.
The audio is saved as an MP3 file.
The audio file can be played directly. """
tts = gTTS(text=text, lang='en')
tts.save("hi_voice.mp3")
Audio("hi_voice.mp3")