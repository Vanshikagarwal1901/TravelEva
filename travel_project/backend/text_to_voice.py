from gtts import gTTS
import os


class TextToVoiceConverter:
    """Convert text to speech and save as MP3 file."""
    
    def convert_to_voice(self, text, lang='en', output_file='voice_note.mp3'):
        """Convert text to speech and save as audio file.
        
        Args:
            text (str): Text to convert to speech
            lang (str): Language code (en, es, fr, de, hi)
            output_file (str): Output filename
            
        Returns:
            str: Path to saved audio file
        """
        os.makedirs('voice_notes', exist_ok=True)
        
        tts = gTTS(text=text, lang=lang)
        audio_path = f'voice_notes/{output_file}'
        tts.save(audio_path)
        
        return audio_path


def main():
    """Main function to run the text-to-voice converter."""
    converter = TextToVoiceConverter()
    
    print("Text-to-Voice Converter")
    print("=" * 25)
    
    text = input("Enter text: ")
    lang = input("Language (en/es/fr/de/hi): ") or 'en'
    filename = input("Output filename (default: voice_note.mp3): ") or 'voice_note.mp3'
    
    try:
        audio_file = converter.convert_to_voice(text, lang, filename)
        print(f"\n✅ Success!")
        print(f"Audio saved: {audio_file}")
    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    main()