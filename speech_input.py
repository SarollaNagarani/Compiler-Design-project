"""
Speech Input Module for Voice Command DSL Compiler
Uses SpeechRecognition library with Google Speech API
Converts speech to text for DSL processing
"""

import speech_recognition as sr
import pyttsx3


class VoiceSpeechHandler:
    """
    Handles voice input and output
    - Speech-to-Text using Google Speech Recognition
    - Text-to-Speech using pyttsx3
    """
    
    def __init__(self):
        """Initialize speech recognizer and text-to-speech engine"""
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Initialize text-to-speech engine
        try:
            self.tts_engine = pyttsx3.init()
            self.tts_engine.setProperty('rate', 150)  # Speed of speech
            self.tts_engine.setProperty('volume', 0.9)  # Volume (0.0 to 1.0)
        except Exception as e:
            print(f"Warning: TTS engine initialization failed: {e}")
            self.tts_engine = None
        
        # Adjust for ambient noise on initialization
        print("Calibrating microphone for ambient noise... Please wait.")
        try:
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
            print("Microphone calibrated.")
        except Exception as e:
            print(f"Warning: Could not calibrate microphone: {e}")
    
    def listen_for_command(self, timeout=5, phrase_time_limit=5):
        """
        Listen for voice input and convert to text
        
        Args:
            timeout: Maximum time to wait for phrase to start (seconds)
            phrase_time_limit: Maximum time for phrase (seconds)
        
        Returns:
            dict: {"success": bool, "text": str or None, "message": str}
        """
        try:
            with self.microphone as source:
                print("Listening... Speak now!")
                
                # Listen for audio input
                audio = self.recognizer.listen(
                    source,
                    timeout=timeout,
                    phrase_time_limit=phrase_time_limit
                )
                
                print("Processing speech...")
                
                # Recognize speech using Google Speech Recognition
                text = self.recognizer.recognize_google(audio)
                
                print(f"Recognized: {text}")
                return {
                    "success": True,
                    "text": text,
                    "message": "Speech recognized successfully"
                }
                
        except sr.WaitTimeoutError:
            return {
                "success": False,
                "text": None,
                "message": "No speech detected within timeout period"
            }
        except sr.UnknownValueError:
            return {
                "success": False,
                "text": None,
                "message": "Could not understand audio"
            }
        except sr.RequestError as e:
            return {
                "success": False,
                "text": None,
                "message": f"Could not request results from Google Speech Recognition service: {e}"
            }
        except Exception as e:
            return {
                "success": False,
                "text": None,
                "message": f"Error during speech recognition: {str(e)}"
            }
    
    def speak(self, text):
        """
        Convert text to speech output
        
        Args:
            text: String to speak
        
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            if self.tts_engine:
                print(f"Speaking: {text}")
                self.tts_engine.say(text)
                self.tts_engine.runAndWait()
                return True
            else:
                print(f"TTS not available. Message: {text}")
                return False
        except Exception as e:
            print(f"Error during text-to-speech: {e}")
            return False
    
    def test_microphone(self):
        """Test if microphone is available and working"""
        try:
            mic_list = sr.Microphone.list_microphone_names()
            print("\nAvailable microphones:")
            for i, mic_name in enumerate(mic_list):
                print(f"  {i}: {mic_name}")
            return True
        except Exception as e:
            print(f"Error testing microphone: {e}")
            return False


# Test function for standalone execution
if __name__ == "__main__":
    print("=" * 60)
    print("VOICE SPEECH HANDLER - TEST")
    print("=" * 60)
    
    handler = VoiceSpeechHandler()
    
    # Test microphone availability
    handler.test_microphone()
    
    # Test text-to-speech
    print("\n--- Testing Text-to-Speech ---")
    handler.speak("Voice command system initialized")
    
    # Test speech recognition
    print("\n--- Testing Speech Recognition ---")
    print("Say a command like 'open chrome' or 'play music'")
    
    result = handler.listen_for_command()
    
    if result["success"]:
        print(f"\nSuccess! Recognized text: {result['text']}")
        handler.speak(f"You said: {result['text']}")
    else:
        print(f"\nFailed: {result['message']}")
        handler.speak("Could not recognize your command")