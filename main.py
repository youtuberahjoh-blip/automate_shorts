import os
from script_generator import generate_script
from tts import generate_audio
from video_creator import create_video

def main():
    print("=== YouTube Shorts Generator ===")
    
    # 1. Generate Script
    print("\n--- Step 1: Generating Script ---")
    script = generate_script()
    print(f"Generated Script:\n{script}")
    
    # 2. Generate Audio
    print("\n--- Step 2: Generating Audio ---")
    audio_file = "output/speech.mp3"
    generate_audio(script, audio_file)
    
    # 3. Create Video
    print("\n--- Step 3: Creating Video ---")
    output_video = "output/video.mp4"
    create_video(audio_file, script, output_video)
    
    print("\n=== Success! ===")
    print(f"Short saved to {output_video}")

if __name__ == '__main__':
    # Ensure output directory exists before running
    os.makedirs("output", exist_ok=True)
    main()
