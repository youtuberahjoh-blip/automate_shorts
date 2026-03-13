from gtts import gTTS
import os

def generate_audio(text, output_filename="speech.mp3"):
    """
    Converts the provided text to speech using gTTS and saves it as an MP3.
    """
    print(f"Generating TTS for: '{text}'")
    
    # Initialize gTTS with the text (default is English)
    tts = gTTS(text=text, lang='en', slow=False)
    
    # Ensure output directory exists if provided in the filename
    output_dir = os.path.dirname(output_filename)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    
    # Save the file
    tts.save(output_filename)
    print(f"Saved audio to: {output_filename}")
    
    return output_filename

if __name__ == '__main__':
    # Test
    generate_audio("Did you know? This is a test for the text to speech engine.", "output/test_speech.mp3")
