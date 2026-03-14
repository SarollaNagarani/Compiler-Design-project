# 🎤 Voice Command DSL Compiler

A complete Domain-Specific Language (DSL) compiler for executing voice commands using Python. This project implements a full compiler pipeline with lexical analysis, parsing, and code execution for natural language voice commands.

---

## 📋 Table of Contents

- [Features](#features)
- [Architecture](#architecture)
- [Installation](#installation)
- [Usage](#usage)
- [Supported Commands](#supported-commands)
- [Project Structure](#project-structure)
- [Technical Details](#technical-details)
- [Examples](#examples)
- [Troubleshooting](#troubleshooting)

---

## ✨ Features

### Core Features
- ✅ **Speech-to-Text Recognition** using Google Speech API
- ✅ **DSL Compiler** built with PLY (Python Lex-Yacc)
- ✅ **Lexical Analysis** - Tokenizes voice commands
- ✅ **Syntax Analysis** - Parses commands using grammar rules
- ✅ **Semantic Execution** - Executes system commands
- ✅ **Error Handling** - Graceful error reporting
- ✅ **Command Logging** - Tracks all executed commands with timestamps

### Bonus Features
- 🎨 **GUI Interface** - Beautiful Tkinter-based graphical interface
- 🔊 **Text-to-Speech** - Voice feedback using pyttsx3
- 📊 **Statistics** - Command execution analytics
- 📝 **History Tracking** - View past commands and results
- 🧪 **Unit Tests** - Comprehensive test suite

---

## 🏗️ Architecture

```
┌─────────────────┐
│  Voice Input    │
│  (Microphone)   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Speech-to-Text  │
│ (Google API)    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│     Lexer       │
│  (Tokenization) │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│     Parser      │
│ (Grammar Rules) │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│    Actions      │
│ (System Exec)   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│     Logger      │
│   (Tracking)    │
└─────────────────┘
```

---

## 📦 Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)
- Microphone (for voice input)
- Internet connection (for Google Speech API)

### Step-by-Step Installation

1. **Clone or Download the Project**
   ```bash
   # Download and extract, or create the folder structure
   mkdir voice_dsl_compiler
   cd voice_dsl_compiler
   ```

2. **Create Virtual Environment** (Recommended)
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install PyAudio** (Required for microphone access)
   
   **Windows:**
   ```bash
   pip install pyaudio
   ```
   
   **macOS:**
   ```bash
   brew install portaudio
   pip install pyaudio
   ```
   
   **Linux (Ubuntu/Debian):**
   ```bash
   sudo apt-get install python3-pyaudio
   pip install pyaudio
   ```

5. **Verify Installation**
   ```bash
   python main.py --no-voice
   ```

---

## 🚀 Usage

### Command Line Interface (CLI)

1. **Start the application:**
   ```bash
   python main.py
   ```

2. **Choose a mode:**
   - **Option 1**: Voice Command Mode (requires microphone)
   - **Option 2**: Text Command Mode (keyboard input)
   - **Option 3**: Show Help
   - **Option 4**: View Logs
   - **Option 5**: View Statistics
   - **Option 6**: Exit

### Graphical User Interface (GUI)

1. **Launch the GUI:**
   ```bash
   python gui.py
   ```

2. **Using the GUI:**
   - Click **"Start Listening"** to enable voice recognition
   - Type commands in the text input field
   - View real-time execution results
   - Check command history in the right panel
   - Click **"Show Statistics"** for analytics

### Command Line Arguments

```bash
# Disable voice recognition (text-only mode)
python main.py --no-voice

# Disable text-to-speech feedback
python main.py --no-tts

# Both disabled
python main.py --no-voice --no-tts
```

---

## 🎯 Supported Commands

### Application Control
```
open chrome          # Open Google Chrome
open notepad         # Open Notepad
open calculator      # Open Calculator
open explorer        # Open File Explorer
close chrome         # Close Chrome
```

### Media Control
```
play music          # Play music
pause               # Pause playback
stop                # Stop playback
next                # Next track
previous            # Previous track
```

### File Operations
```
create folder ProjectName    # Create a folder
create file test.txt         # Create a file
delete file oldfile.txt      # Delete a file
delete folder OldFolder      # Delete a folder
```

### Search
```
search google for python tutorials     # Search on Google
search youtube for coding videos       # Search on YouTube
```

### System Commands
```
screenshot              # Take screenshot (saved as screenshot_TIMESTAMP.png)
screenshot myimage      # Take screenshot with custom name
volume up               # Increase volume
volume down             # Decrease volume
mute                    # Mute audio
unmute                  # Unmute audio
```

### Information
```
time                   # Get current time
date                   # Get current date
weather                # Get weather (requires API integration)
```

### System Power (Disabled for Safety)
```
shutdown               # Shutdown computer (disabled by default)
restart                # Restart computer (disabled by default)
```

---

## 📁 Project Structure

```
voice_dsl_compiler/
│
├── lexer.py                 # Lexical analyzer using PLY
├── parser.py                # Grammar rules and parsing logic
├── actions.py               # System command execution functions
├── speech_input.py          # Voice recognition and TTS
├── logger.py                # Command logging system
├── main.py                  # Main CLI controller
├── gui.py                   # Tkinter GUI application
├── requirements.txt         # Python dependencies
├── README.md                # This file
├── .gitignore              # Git ignore patterns
│
└── tests/
    └── test_commands.py     # Unit tests
```

---

## 🔧 Technical Details

### Lexer (lexer.py)
- **Technology**: PLY (Python Lex-Yacc)
- **Function**: Tokenizes voice commands into meaningful tokens
- **Tokens**: OPEN, PLAY, DELETE, CREATE, SEARCH, etc.

### Parser (parser.py)
- **Technology**: PLY's yacc module
- **Function**: Parses tokens according to grammar rules
- **Grammar**:
  ```
  command → OPEN app_name
  command → DELETE file_name
  command → SEARCH GOOGLE FOR query
  ```

### Actions (actions.py)
- **Function**: Executes system-level commands
- **Cross-Platform**: Supports Windows, macOS, and Linux
- **Safety**: Dangerous commands (shutdown/restart) disabled by default

### Speech Input (speech_input.py)
- **STT**: Google Speech Recognition API
- **TTS**: pyttsx3 engine
- **Features**: Ambient noise calibration, error handling

### Logger (logger.py)
- **Format**: JSON
- **Data**: Timestamp, command, source, success status, message
- **Features**: Statistics, export to text format

---

## 📝 Examples

### Example 1: Open Application
```
Voice Input: "Open Chrome"

Lexer Output: [OPEN, CHROME]
Parser: Matches rule "OPEN app_name"
Action: execute_open("chrome")
Result: ✓ Opening Chrome
```

### Example 2: Create Folder
```
Voice Input: "Create folder MyProject"

Lexer Output: [CREATE, FOLDER, IDENTIFIER("MyProject")]
Parser: Matches rule "CREATE FOLDER identifier"
Action: execute_create("MyProject", "folder")
Result: ✓ Created folder: MyProject
```

### Example 3: Search
```
Voice Input: "Search Google for Python tutorials"

Lexer Output: [SEARCH, GOOGLE, FOR, IDENTIFIER("Python"), IDENTIFIER("tutorials")]
Parser: Matches rule "SEARCH GOOGLE FOR query"
Action: execute_search("Python tutorials", "google")
Result: ✓ Searching google for: Python tutorials
```

---

## 🐛 Troubleshooting

### Microphone Not Working
```bash
# Test microphone availability
python speech_input.py
```
**Solutions:**
- Check microphone permissions in system settings
- Ensure PyAudio is properly installed
- Try a different microphone

### Google Speech API Errors
**Error**: "Could not request results from Google Speech Recognition service"

**Solutions:**
- Check internet connection
- Google API may be temporarily unavailable
- Rate limits may apply for heavy usage

### Import Errors
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

### PLY Parser Errors
**Error**: "parser.out" file conflicts

**Solution:**
```bash
# Delete generated PLY files
rm parser.out parsetab.py
python main.py
```

### Volume Control Not Working
**Note**: Volume control requires additional tools:
- **Windows**: nircmd (not included)
- **macOS**: osascript (built-in)
- **Linux**: amixer (install alsa-utils)

---

## 🧪 Running Tests

```bash
# Run all unit tests
python tests/test_commands.py

# Test individual components
python lexer.py          # Test lexer
python parser.py         # Test parser
python actions.py        # Test actions
python speech_input.py   # Test speech recognition
python logger.py         # Test logging
```

---

## 🔐 Safety Features

1. **Dangerous Commands Disabled**: Shutdown and restart are disabled by default
2. **Path Validation**: Prevents deletion of system files
3. **Error Handling**: All operations wrapped in try-catch blocks
4. **Logging**: All commands logged for audit trail

---

## 🚀 Future Enhancements

- [ ] Custom wake word detection
- [ ] Multi-language support
- [ ] Plugin system for custom commands
- [ ] Remote execution capabilities
- [ ] Machine learning for command prediction
- [ ] Integration with smart home devices
- [ ] Voice authentication

---

## 📄 License

This project is provided as-is for educational purposes.

---

## 👥 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

---

## 📞 Support

For issues, questions, or suggestions:
- Check the Troubleshooting section
- Review the examples
- Run the test suite
- Check system logs

---

## 🎓 Learning Resources

- **PLY Documentation**: http://www.dabeaz.com/ply/
- **Speech Recognition**: https://pypi.org/project/SpeechRecognition/
- **Compiler Design**: Dragon Book (Compilers: Principles, Techniques, and Tools)

---

**Happy Voice Commanding! 🎤✨**