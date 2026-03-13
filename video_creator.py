import os
from moviepy.editor import AudioFileClip, ImageClip, concatenate_videoclips
from PIL import Image, ImageDraw, ImageFont
import math
import textwrap

def generate_text_image(text, output_path, resolution=(1080, 1920), bg_color=(255, 204, 0)):
    """
    Creates an image with the given text centered, using Pillow.
    This avoids MoviePy's ImageMagick dependency issues on CI.
    """
    img = Image.new('RGB', resolution, color=bg_color)
    draw = ImageDraw.Draw(img)
    
    # Try to load a nice font, fallback to default
    try:
        # Standard paths for fonts, Arial is usually available on Windows and Ubuntu
        font = ImageFont.truetype("arialbd.ttf", 90)
    except IOError:
        try:
            # Fallback for Ubuntu runners
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 90)
        except IOError:
            # Final fallback
            font = ImageFont.load_default()
            
    # Wrap text to fit screen
    # ~25 characters per line at font size 90 on a 1080px width
    wrapped_text = textwrap.fill(text, width=20)
    
    # Calculate text bounding box to center it
    bbox = draw.textbbox((0, 0), wrapped_text, font=font)
    w = bbox[2] - bbox[0]
    h = bbox[3] - bbox[1]
    
    x = (resolution[0] - w) / 2
    y = (resolution[1] - h) / 2
    
    # Draw text with outline for better visibility
    outline_color = (0, 0, 0)
    text_color = (255, 255, 255)
    
    # Draw outline
    thickness = 4
    for dx in range(-thickness, thickness+1):
        for dy in range(-thickness, thickness+1):
            if dx*dx + dy*dy <= thickness*thickness:
                draw.text((x+dx, y+dy), wrapped_text, font=font, fill=outline_color, align="center")
                
    # Draw main text
    draw.text((x, y), wrapped_text, font=font, fill=text_color, align="center")
    
    img.save(output_path)
    return output_path

def create_video(audio_path, script_text, output_path="output/video.mp4"):
    """
    Creates the final video with text subtitles corresponding to the audio.
    """
    print("Loading audio...")
    audio = AudioFileClip(audio_path)
    duration = audio.duration
    
    # Split the script into chunks for subtitles
    # We will just roughly distribute the text over the duration of the audio
    words = script_text.split()
    words_per_chunk = 4 # Show 4 words at a time
    chunks = [" ".join(words[i:i+words_per_chunk]) for i in range(0, len(words), words_per_chunk)]
    
    chunk_duration = duration / len(chunks)
    
    os.makedirs("output/temp", exist_ok=True)
    
    print(f"Generating video of duration {duration:.2f}s with {len(chunks)} text chunks...")
    clips = []
    
    # Background colors to cycle through
    colors = [
        (255, 107, 107), # Coral Red
        (78, 205, 196),  # Teal
        (69, 183, 209),  # Light Blue
        (249, 160, 63),  # Orange
        (150, 107, 255)  # Purple
    ]
    
    for i, chunk in enumerate(chunks):
        img_path = f"output/temp/frame_{i}.png"
        bg_color = colors[i % len(colors)]
        generate_text_image(chunk, img_path, bg_color=bg_color)
        
        # Create an ImageClip for this chunk
        img_clip = ImageClip(img_path).set_duration(chunk_duration)
        clips.append(img_clip)

    # Concatenate all clips
    print("Concatenating clips...")
    final_video = concatenate_videoclips(clips, method="compose")
    
    # Set the audio
    final_video = final_video.set_audio(audio)
    
    # Ensure dimensions
    final_video = final_video.resize((1080, 1920))
    
    print(f"Writing final video to {output_path}...")
    # FPS can be low for shorts with static text
    final_video.write_videofile(
        output_path, 
        fps=24, 
        codec="libx264", 
        audio_codec="aac",
        preset="ultrafast",
        threads=4
    )
    
    print("Video generation complete!")
    return output_path

if __name__ == '__main__':
    # Try mock testing if audio exists
    if os.path.exists("output/test_speech.mp3"):
        create_video("output/test_speech.mp3", "Did you know? This is a test for the text to speech engine.", "output/test_video.mp4")
    else:
        print("Run tts.py first to generate test_speech.mp3")
