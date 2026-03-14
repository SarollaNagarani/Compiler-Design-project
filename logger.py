"""
Logger Module for Voice Command DSL Compiler
Logs all recognized commands with timestamps
Maintains command history for analysis and debugging
"""

import os
import json
from datetime import datetime


class CommandLogger:
    """
    Logs voice commands and their execution results
    Stores logs in JSON format for easy parsing
    """
    
    def __init__(self, log_file="command_log.json"):
        """
        Initialize logger with log file
        
        Args:
            log_file: Path to log file (default: command_log.json)
        """
        self.log_file = log_file
        self.logs = []
        self.load_logs()
    
    def load_logs(self):
        """Load existing logs from file"""
        try:
            if os.path.exists(self.log_file):
                with open(self.log_file, 'r') as f:
                    self.logs = json.load(f)
                print(f"Loaded {len(self.logs)} previous log entries")
            else:
                self.logs = []
        except Exception as e:
            print(f"Error loading logs: {e}")
            self.logs = []
    
    def save_logs(self):
        """Save logs to file"""
        try:
            with open(self.log_file, 'w') as f:
                json.dump(self.logs, f, indent=2)
        except Exception as e:
            print(f"Error saving logs: {e}")
    
    def log_command(self, command_text, result, recognized_from="text"):
        """
        Log a command execution
        
        Args:
            command_text: The command text that was executed
            result: The result dictionary from action execution
            recognized_from: Source of command ("voice" or "text")
        """
        log_entry = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "command": command_text,
            "source": recognized_from,
            "success": result.get("success", False) if result else False,
            "message": result.get("message", "No message") if result else "No result",
        }
        
        self.logs.append(log_entry)
        self.save_logs()
        
        return log_entry
    
    def get_recent_logs(self, count=10):
        """
        Get most recent log entries
        
        Args:
            count: Number of entries to return
        
        Returns:
            list: Recent log entries
        """
        return self.logs[-count:] if len(self.logs) >= count else self.logs
    
    def get_successful_commands(self):
        """Get all successful command executions"""
        return [log for log in self.logs if log.get("success", False)]
    
    def get_failed_commands(self):
        """Get all failed command executions"""
        return [log for log in self.logs if not log.get("success", True)]
    
    def get_statistics(self):
        """
        Generate statistics from logs
        
        Returns:
            dict: Statistics about command execution
        """
        total = len(self.logs)
        successful = len(self.get_successful_commands())
        failed = len(self.get_failed_commands())
        
        # Count commands by type
        command_types = {}
        for log in self.logs:
            cmd = log.get("command", "").split()[0].lower()
            command_types[cmd] = command_types.get(cmd, 0) + 1
        
        return {
            "total_commands": total,
            "successful": successful,
            "failed": failed,
            "success_rate": f"{(successful/total*100):.2f}%" if total > 0 else "0%",
            "command_types": command_types,
        }
    
    def clear_logs(self):
        """Clear all logs"""
        self.logs = []
        self.save_logs()
        print("All logs cleared")
    
    def export_logs_text(self, output_file="command_log.txt"):
        """
        Export logs to human-readable text file
        
        Args:
            output_file: Path to output text file
        """
        try:
            with open(output_file, 'w') as f:
                f.write("=" * 60 + "\n")
                f.write("VOICE COMMAND EXECUTION LOG\n")
                f.write("=" * 60 + "\n\n")
                
                for i, log in enumerate(self.logs, 1):
                    f.write(f"Entry #{i}\n")
                    f.write(f"Timestamp: {log['timestamp']}\n")
                    f.write(f"Command: {log['command']}\n")
                    f.write(f"Source: {log['source']}\n")
                    f.write(f"Status: {'SUCCESS' if log['success'] else 'FAILED'}\n")
                    f.write(f"Message: {log['message']}\n")
                    f.write("-" * 60 + "\n\n")
                
                # Add statistics
                stats = self.get_statistics()
                f.write("\n" + "=" * 60 + "\n")
                f.write("STATISTICS\n")
                f.write("=" * 60 + "\n")
                f.write(f"Total Commands: {stats['total_commands']}\n")
                f.write(f"Successful: {stats['successful']}\n")
                f.write(f"Failed: {stats['failed']}\n")
                f.write(f"Success Rate: {stats['success_rate']}\n")
                
            print(f"Logs exported to {output_file}")
        except Exception as e:
            print(f"Error exporting logs: {e}")
    
    def display_logs(self, count=10):
        """Display recent logs in console"""
        recent = self.get_recent_logs(count)
        print("\n" + "=" * 60)
        print(f"RECENT COMMANDS (Last {len(recent)})")
        print("=" * 60)
        
        for i, log in enumerate(recent, 1):
            status = "✓" if log["success"] else "✗"
            print(f"{i}. [{log['timestamp']}] {status} {log['command']}")
            print(f"   → {log['message']}")
        
        print("=" * 60 + "\n")


# Test function
if __name__ == "__main__":
    logger = CommandLogger("test_log.json")
    
    # Log some test commands
    logger.log_command("open chrome", {"success": True, "message": "Opening chrome"}, "voice")
    logger.log_command("play music", {"success": True, "message": "Playing music"}, "voice")
    logger.log_command("invalid command", {"success": False, "message": "Unrecognized command"}, "text")
    
    # Display logs
    logger.display_logs()
    
    # Show statistics
    stats = logger.get_statistics()
    print("Statistics:")
    print(json.dumps(stats, indent=2))
    
    # Export logs
    logger.export_logs_text("test_export.txt")