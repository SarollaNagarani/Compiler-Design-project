"""
GUI Module for Voice Command DSL Compiler
Provides a graphical interface using Tkinter
Shows recognized text, execution results, and command history
"""

import tkinter as tk
from tkinter import ttk, scrolledtext
import threading
from parser import VoiceCommandParser
from speech_input import VoiceSpeechHandler
from logger import CommandLogger


class VoiceCommandGUI:
    """
    Graphical User Interface for Voice Command System
    """
    
    def __init__(self, root):
        """Initialize the GUI"""
        self.root = root
        self.root.title("Voice Command DSL Compiler")
        self.root.geometry("800x600")
        self.root.configure(bg="#2c3e50")
        
        # Initialize components
        self.parser = VoiceCommandParser()
        self.speech_handler = VoiceSpeechHandler()
        self.logger = CommandLogger()
        
        # State variables
        self.is_listening = False
        
        # Setup GUI components
        self.setup_gui()
    
    def setup_gui(self):
        """Create and layout GUI components"""
        
        # Title Frame
        title_frame = tk.Frame(self.root, bg="#34495e", height=80)
        title_frame.pack(fill=tk.X, padx=10, pady=10)
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame,
            text="🎤 Voice Command DSL Compiler",
            font=("Arial", 24, "bold"),
            bg="#34495e",
            fg="white"
        )
        title_label.pack(expand=True)
        
        # Main container
        main_frame = tk.Frame(self.root, bg="#2c3e50")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Left panel - Controls and Input
        left_panel = tk.Frame(main_frame, bg="#34495e", width=350)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 5), pady=5)
        left_panel.pack_propagate(False)
        
        # Control buttons
        controls_frame = tk.Frame(left_panel, bg="#34495e")
        controls_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.listen_button = tk.Button(
            controls_frame,
            text="🎤 Start Listening",
            command=self.toggle_listening,
            font=("Arial", 12, "bold"),
            bg="#27ae60",
            fg="white",
            activebackground="#229954",
            relief=tk.RAISED,
            bd=3,
            cursor="hand2",
            height=2
        )
        self.listen_button.pack(fill=tk.X, pady=5)
        
        # Text input frame
        input_frame = tk.LabelFrame(
            left_panel,
            text="Text Input",
            bg="#34495e",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=10,
            pady=10
        )
        input_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.text_input = tk.Entry(
            input_frame,
            font=("Arial", 11),
            bg="#ecf0f1",
            relief=tk.FLAT,
            bd=5
        )
        self.text_input.pack(fill=tk.X, pady=5)
        self.text_input.bind("<Return>", lambda e: self.process_text_command())
        
        execute_button = tk.Button(
            input_frame,
            text="Execute Command",
            command=self.process_text_command,
            font=("Arial", 10, "bold"),
            bg="#3498db",
            fg="white",
            activebackground="#2980b9",
            relief=tk.RAISED,
            bd=2,
            cursor="hand2"
        )
        execute_button.pack(fill=tk.X, pady=5)
        
        # Status frame
        status_frame = tk.LabelFrame(
            left_panel,
            text="Status",
            bg="#34495e",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=10,
            pady=10
        )
        status_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.status_text = scrolledtext.ScrolledText(
            status_frame,
            wrap=tk.WORD,
            font=("Consolas", 9),
            bg="#2c3e50",
            fg="#ecf0f1",
            relief=tk.FLAT,
            bd=0,
            state=tk.DISABLED
        )
        self.status_text.pack(fill=tk.BOTH, expand=True)
        
        # Right panel - Output and History
        right_panel = tk.Frame(main_frame, bg="#34495e")
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, pady=5)
        
        # Recognized text display
        recognized_frame = tk.LabelFrame(
            right_panel,
            text="Recognized Command",
            bg="#34495e",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=10,
            pady=10
        )
        recognized_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.recognized_label = tk.Label(
            recognized_frame,
            text="No command yet",
            font=("Arial", 14, "bold"),
            bg="#ecf0f1",
            fg="#2c3e50",
            relief=tk.RIDGE,
            bd=3,
            height=2,
            anchor=tk.W,
            padx=10
        )
        self.recognized_label.pack(fill=tk.X)
        
        # Result display
        result_frame = tk.LabelFrame(
            right_panel,
            text="Execution Result",
            bg="#34495e",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=10,
            pady=10
        )
        result_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.result_label = tk.Label(
            result_frame,
            text="Waiting for command...",
            font=("Arial", 11),
            bg="#ecf0f1",
            fg="#7f8c8d",
            relief=tk.RIDGE,
            bd=3,
            height=2,
            anchor=tk.W,
            padx=10,
            wraplength=380,
            justify=tk.LEFT
        )
        self.result_label.pack(fill=tk.X)
        
        # Command history
        history_frame = tk.LabelFrame(
            right_panel,
            text="Command History",
            bg="#34495e",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=10,
            pady=10
        )
        history_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.history_text = scrolledtext.ScrolledText(
            history_frame,
            wrap=tk.WORD,
            font=("Consolas", 9),
            bg="#2c3e50",
            fg="#ecf0f1",
            relief=tk.FLAT,
            bd=0,
            state=tk.DISABLED
        )
        self.history_text.pack(fill=tk.BOTH, expand=True)
        
        # Bottom buttons
        button_frame = tk.Frame(right_panel, bg="#34495e")
        button_frame.pack(fill=tk.X, padx=10, pady=5)
        
        clear_button = tk.Button(
            button_frame,
            text="Clear History",
            command=self.clear_history,
            font=("Arial", 9),
            bg="#e74c3c",
            fg="white",
            activebackground="#c0392b",
            cursor="hand2"
        )
        clear_button.pack(side=tk.LEFT, padx=5)
        
        stats_button = tk.Button(
            button_frame,
            text="Show Statistics",
            command=self.show_statistics,
            font=("Arial", 9),
            bg="#9b59b6",
            fg="white",
            activebackground="#8e44ad",
            cursor="hand2"
        )
        stats_button.pack(side=tk.LEFT, padx=5)
        
        # Initial status message
        self.add_status("System initialized and ready!")
        self.load_recent_history()
    
    def add_status(self, message):
        """Add a message to the status display"""
        self.status_text.config(state=tk.NORMAL)
        self.status_text.insert(tk.END, f"{message}\n")
        self.status_text.see(tk.END)
        self.status_text.config(state=tk.DISABLED)
    
    def add_history(self, command, result, success):
        """Add a command to the history display"""
        self.history_text.config(state=tk.NORMAL)
        status_icon = "✓" if success else "✗"
        color_tag = "success" if success else "error"
        
        # Configure tags
        self.history_text.tag_config("success", foreground="#27ae60")
        self.history_text.tag_config("error", foreground="#e74c3c")
        
        self.history_text.insert(tk.END, f"{status_icon} ", color_tag)
        self.history_text.insert(tk.END, f"{command}\n")
        self.history_text.insert(tk.END, f"  → {result}\n\n")
        self.history_text.see(tk.END)
        self.history_text.config(state=tk.DISABLED)
    
    def toggle_listening(self):
        """Toggle voice listening on/off"""
        if not self.is_listening:
            # Start listening
            self.is_listening = True
            self.listen_button.config(
                text="⏸ Stop Listening",
                bg="#e74c3c"
            )
            self.add_status("Voice listening started...")
            
            # Start listening in separate thread
            thread = threading.Thread(target=self.listen_for_voice, daemon=True)
            thread.start()
        else:
            # Stop listening
            self.is_listening = False
            self.listen_button.config(
                text="🎤 Start Listening",
                bg="#27ae60"
            )
            self.add_status("Voice listening stopped.")
    
    def listen_for_voice(self):
        """Listen for voice commands (runs in separate thread)"""
        while self.is_listening:
            try:
                self.add_status("Listening for command...")
                result = self.speech_handler.listen_for_command(timeout=3)
                
                if not self.is_listening:
                    break
                
                if result["success"]:
                    command_text = result["text"]
                    self.root.after(0, self.process_voice_command, command_text)
                else:
                    if "timeout" not in result["message"].lower():
                        self.root.after(0, self.add_status, f"Error: {result['message']}")
            
            except Exception as e:
                self.root.after(0, self.add_status, f"Error: {str(e)}")
                break
        
        # Reset button when stopped
        self.root.after(0, lambda: self.listen_button.config(
            text="🎤 Start Listening",
            bg="#27ae60"
        ))
        self.is_listening = False
    
    def process_voice_command(self, command_text):
        """Process a voice command"""
        self.recognized_label.config(text=command_text, fg="#2c3e50")
        self.add_status(f"Recognized: {command_text}")
        
        # Parse and execute
        result = self.parser.parse(command_text.lower())
        
        # Log the command
        self.logger.log_command(command_text, result, "voice")
        
        # Update result display
        if result and result.get("success"):
            self.result_label.config(
                text=result["message"],
                fg="#27ae60"
            )
            self.add_status(f"✓ Success: {result['message']}")
            self.add_history(command_text, result["message"], True)
            
            # Speak the result
            if self.speech_handler:
                threading.Thread(
                    target=self.speech_handler.speak,
                    args=(result["message"],),
                    daemon=True
                ).start()
        else:
            message = result.get("message", "Command failed") if result else "Command not recognized"
            self.result_label.config(
                text=message,
                fg="#e74c3c"
            )
            self.add_status(f"✗ Failed: {message}")
            self.add_history(command_text, message, False)
    
    def process_text_command(self):
        """Process a text command from input field"""
        command_text = self.text_input.get().strip()
        
        if not command_text:
            return
        
        self.recognized_label.config(text=command_text, fg="#2c3e50")
        self.add_status(f"Processing: {command_text}")
        
        # Parse and execute
        result = self.parser.parse(command_text.lower())
        
        # Log the command
        self.logger.log_command(command_text, result, "text")
        
        # Update result display
        if result and result.get("success"):
            self.result_label.config(
                text=result["message"],
                fg="#27ae60"
            )
            self.add_status(f"✓ Success: {result['message']}")
            self.add_history(command_text, result["message"], True)
        else:
            message = result.get("message", "Command failed") if result else "Command not recognized"
            self.result_label.config(
                text=message,
                fg="#e74c3c"
            )
            self.add_status(f"✗ Failed: {message}")
            self.add_history(command_text, message, False)
        
        # Clear input
        self.text_input.delete(0, tk.END)
    
    def clear_history(self):
        """Clear command history"""
        self.history_text.config(state=tk.NORMAL)
        self.history_text.delete(1.0, tk.END)
        self.history_text.config(state=tk.DISABLED)
        self.add_status("History cleared")
    
    def show_statistics(self):
        """Show command execution statistics"""
        stats = self.logger.get_statistics()
        
        stats_window = tk.Toplevel(self.root)
        stats_window.title("Command Statistics")
        stats_window.geometry("400x300")
        stats_window.configure(bg="#2c3e50")
        
        # Title
        title = tk.Label(
            stats_window,
            text="📊 Command Statistics",
            font=("Arial", 16, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        title.pack(pady=10)
        
        # Stats frame
        stats_frame = tk.Frame(stats_window, bg="#34495e", padx=20, pady=20)
        stats_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Display statistics
        stats_text = f"""
Total Commands: {stats['total_commands']}
Successful: {stats['successful']}
Failed: {stats['failed']}
Success Rate: {stats['success_rate']}

Most Used Commands:
"""
        
        for cmd, count in sorted(stats['command_types'].items(), key=lambda x: x[1], reverse=True)[:5]:
            stats_text += f"  • {cmd}: {count} times\n"
        
        label = tk.Label(
            stats_frame,
            text=stats_text,
            font=("Consolas", 11),
            bg="#34495e",
            fg="white",
            justify=tk.LEFT
        )
        label.pack()
        
        # Close button
        close_btn = tk.Button(
            stats_window,
            text="Close",
            command=stats_window.destroy,
            font=("Arial", 10),
            bg="#e74c3c",
            fg="white",
            cursor="hand2"
        )
        close_btn.pack(pady=10)
    
    def load_recent_history(self):
        """Load recent command history from logger"""
        recent = self.logger.get_recent_logs(10)
        for log in recent:
            self.add_history(
                log['command'],
                log['message'],
                log['success']
            )
    
    def run(self):
        """Start the GUI application"""
        self.root.mainloop()


# Main entry point
if __name__ == "__main__":
    root = tk.Tk()
    app = VoiceCommandGUI(root)
    app.run()