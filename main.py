"""
Main Controller for Voice Command DSL Compiler
Integrates all modules: lexer, parser, speech, actions, and logging
Provides CLI interface for voice command execution
"""

import sys
from parser import VoiceCommandParser
from speech_input import VoiceSpeechHandler
from logger import CommandLogger


class VoiceCommandSystem:
    """
    Main system class that integrates all components
    Provides unified interface for voice command processing
    """
    
    def __init__(self, enable_voice=True, enable_tts=True):
        """
        Initialize the voice command system
        
        Args:
            enable_voice: Enable voice input (default: True)
            enable_tts: Enable text-to-speech output (default: True)
        """
        print("=" * 60)
        print("VOICE COMMAND DSL COMPILER")
        print("=" * 60)
        print("Initializing components...\n")
        
        # Initialize parser
        print("1. Loading DSL Parser...")
        self.parser = VoiceCommandParser()
        print("   ✓ Parser ready")
        
        # Initialize speech handler
        self.enable_voice = enable_voice
        self.enable_tts = enable_tts
        if enable_voice:
            print("2. Initializing Speech Recognition...")
            self.speech_handler = VoiceSpeechHandler()
            print("   ✓ Speech handler ready")
        else:
            self.speech_handler = None
            print("2. Speech Recognition disabled")
        
        # Initialize logger
        print("3. Loading Command Logger...")
        self.logger = CommandLogger()
        print("   ✓ Logger ready")
        
        print("\n" + "=" * 60)
        print("System initialized successfully!")
        print("=" * 60 + "\n")
    
    def process_command(self, command_text, source="text"):
        """
        Process a command through the DSL compiler
        
        Args:
            command_text: The command string to process
            source: Source of command ("voice" or "text")
        
        Returns:
            dict: Result of command execution
        """
        print(f"\n[Processing]: {command_text}")
        
        # Parse and execute the command
        result = self.parser.parse(command_text.lower())
        
        # Log the command
        self.logger.log_command(command_text, result, source)
        
        # Provide feedback
        if result and result.get("success"):
            print(f"[Success]: {result['message']}")
            if self.enable_tts and self.speech_handler:
                self.speech_handler.speak(result['message'])
        else:
            message = result.get("message", "Command failed") if result else "Command failed"
            print(f"[Failed]: {message}")
            if self.enable_tts and self.speech_handler:
                self.speech_handler.speak("Command not recognized")
        
        return result
    
    def voice_mode(self):
        """
        Continuous voice command mode
        Listens for voice commands and executes them
        """
        if not self.enable_voice or not self.speech_handler:
            print("Voice mode is not enabled!")
            return
        
        print("\n" + "=" * 60)
        print("VOICE COMMAND MODE")
        print("=" * 60)
        print("Say 'exit' or 'quit' to stop listening")
        print("Speak your commands clearly...")
        print("=" * 60 + "\n")
        
        if self.enable_tts:
            self.speech_handler.speak("Voice command mode activated")
        
        while True:
            try:
                # Listen for voice input
                result = self.speech_handler.listen_for_command()
                
                if result["success"]:
                    command_text = result["text"]
                    
                    # Check for exit commands
                    if command_text.lower() in ["exit", "quit", "stop listening", "goodbye"]:
                        print("\n[Exiting voice mode]")
                        if self.enable_tts:
                            self.speech_handler.speak("Goodbye")
                        break
                    
                    # Process the command
                    self.process_command(command_text, source="voice")
                else:
                    print(f"[Error]: {result['message']}")
                
            except KeyboardInterrupt:
                print("\n\n[Interrupted by user]")
                break
            except Exception as e:
                print(f"\n[Error]: {str(e)}")
    
    def text_mode(self):
        """
        Interactive text command mode
        Accepts typed commands for testing
        """
        print("\n" + "=" * 60)
        print("TEXT COMMAND MODE")
        print("=" * 60)
        print("Type your commands (or 'exit' to quit)")
        print("=" * 60 + "\n")
        
        while True:
            try:
                command_text = input("Enter command: ").strip()
                
                if not command_text:
                    continue
                
                # Check for exit
                if command_text.lower() in ["exit", "quit", "q"]:
                    print("\n[Exiting text mode]")
                    break
                
                # Check for special commands
                if command_text.lower() == "help":
                    self.show_help()
                    continue
                elif command_text.lower() == "logs":
                    self.logger.display_logs()
                    continue
                elif command_text.lower() == "stats":
                    self.show_statistics()
                    continue
                
                # Process the command
                self.process_command(command_text, source="text")
                
            except KeyboardInterrupt:
                print("\n\n[Interrupted by user]")
                break
            except Exception as e:
                print(f"\n[Error]: {str(e)}")
    
    def show_help(self):
        """Display help information with example commands"""
        help_text = """
╔══════════════════════════════════════════════════════════╗
║              VOICE COMMAND HELP                          ║
╚══════════════════════════════════════════════════════════╝

SUPPORTED COMMANDS:
─────────────────────────────────────────────────────────

APPLICATION CONTROL:
  • open chrome          - Open Google Chrome
  • open notepad         - Open Notepad
  • open calculator      - Open Calculator
  • close chrome         - Close Chrome

MEDIA CONTROL:
  • play music          - Play music
  • pause               - Pause playback
  • stop                - Stop playback
  • next                - Next track
  • previous            - Previous track

FILE OPERATIONS:
  • create folder [name] - Create a new folder
  • create file [name]   - Create a new file
  • delete file [name]   - Delete a file
  • delete folder [name] - Delete a folder

SEARCH:
  • search google for [query]  - Search on Google
  • search youtube for [query] - Search on YouTube

SYSTEM:
  • screenshot          - Take a screenshot
  • volume up           - Increase volume
  • volume down         - Decrease volume
  • mute                - Mute audio
  • unmute              - Unmute audio
  • shutdown            - Shutdown computer (disabled)
  • restart             - Restart computer (disabled)

INFORMATION:
  • time                - Get current time
  • date                - Get current date
  • weather             - Get weather info

SPECIAL COMMANDS (Text Mode Only):
  • help                - Show this help
  • logs                - Show recent command logs
  • stats               - Show execution statistics
  • exit/quit           - Exit the program

═══════════════════════════════════════════════════════════
"""
        print(help_text)
    
    def show_statistics(self):
        """Display command execution statistics"""
        stats = self.logger.get_statistics()
        print("\n" + "=" * 60)
        print("COMMAND EXECUTION STATISTICS")
        print("=" * 60)
        print(f"Total Commands:  {stats['total_commands']}")
        print(f"Successful:      {stats['successful']}")
        print(f"Failed:          {stats['failed']}")
        print(f"Success Rate:    {stats['success_rate']}")
        print("\nMost Used Commands:")
        for cmd, count in sorted(stats['command_types'].items(), key=lambda x: x[1], reverse=True)[:5]:
            print(f"  • {cmd}: {count} times")
        print("=" * 60 + "\n")
    
    def run(self):
        """
        Main run method - shows menu and starts appropriate mode
        """
        while True:
            print("\n" + "=" * 60)
            print("SELECT MODE")
            print("=" * 60)
            print("1. Voice Command Mode (Speech Input)")
            print("2. Text Command Mode (Keyboard Input)")
            print("3. Show Help")
            print("4. View Logs")
            print("5. View Statistics")
            print("6. Exit")
            print("=" * 60)
            
            try:
                choice = input("\nEnter your choice (1-6): ").strip()
                
                if choice == "1":
                    self.voice_mode()
                elif choice == "2":
                    self.text_mode()
                elif choice == "3":
                    self.show_help()
                elif choice == "4":
                    self.logger.display_logs(20)
                elif choice == "5":
                    self.show_statistics()
                elif choice == "6":
                    print("\nThank you for using Voice Command DSL Compiler!")
                    break
                else:
                    print("Invalid choice. Please enter 1-6.")
                    
            except KeyboardInterrupt:
                print("\n\nExiting...")
                break
            except Exception as e:
                print(f"Error: {e}")


def main():
    """Entry point of the application"""
    # Parse command line arguments
    enable_voice = "--no-voice" not in sys.argv
    enable_tts = "--no-tts" not in sys.argv
    
    # Create and run the system
    try:
        system = VoiceCommandSystem(enable_voice=enable_voice, enable_tts=enable_tts)
        system.run()
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user")
    except Exception as e:
        print(f"\nFatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()