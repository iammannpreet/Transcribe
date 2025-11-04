import whisper
import sys
import os

def transcribe_audio(audio_file):
    """Simple function to transcribe audio using Whisper"""
    
    # Check if file exists
    if not os.path.exists(audio_file):
        print(f"❌ Error: File '{audio_file}' not found!")
        return None
    
    print(f"🎤 Loading audio file: {audio_file}")
    
    # Load Whisper model (this will download it the first time)
    print("🧠 Loading Whisper model... (this may take a moment on first run)")
    model = whisper.load_model("base")  # Options: tiny, base, small, medium, large
    
    # Transcribe the audio
    print("⚡ Transcribing audio...")
    result = model.transcribe(audio_file)
    
    return result

def main():
    # Simple usage: python script.py audio_file.wav
    if len(sys.argv) != 2:
        print("Usage: python whisper_simple.py <audio_file>")
        print("Example: python whisper_simple.py recording.wav")
        return
    
    audio_file = sys.argv[1]
    
    # Transcribe
    result = transcribe_audio(audio_file)
    
    if result:
        print("\n" + "="*50)
        print("📝 TRANSCRIPT")
        print("="*50)
        print(result["text"])
        print("="*50)
        
        # Optional: Save to file
        output_file = audio_file.rsplit('.', 1)[0] + '_transcript.txt'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(result["text"])
        
        print(f"💾 Transcript saved to: {output_file}")

if __name__ == "__main__":
    main()