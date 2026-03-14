"""
Parser Module for Voice Command DSL Compiler
Uses PLY (Python Lex-Yacc) for syntax analysis
Defines grammar rules and executes corresponding actions
"""

import ply.yacc as yacc
from lexer import VoiceCommandLexer
import actions


class VoiceCommandParser:
    """
    Parser for voice commands DSL
    Defines production rules and executes actions
    """
    
    def __init__(self):
        self.lexer_instance = VoiceCommandLexer()
        self.lexer = self.lexer_instance.build()
        self.tokens = self.lexer_instance.tokens
        self.parser = yacc.yacc(module=self, debug=False)
        self.result = None
    
    # Grammar Rules (Production Rules)
    # Starting rule
    def p_statement(self, p):
        """statement : command"""
        p[0] = p[1]
    
    # Command can be various types
    def p_command(self, p):
        """command : open_command
                   | close_command
                   | play_command
                   | pause_command
                   | stop_command
                   | next_command
                   | previous_command
                   | delete_command
                   | create_command
                   | search_command
                   | shutdown_command
                   | restart_command
                   | screenshot_command
                   | volume_command
                   | time_command
                   | date_command
                   | weather_command"""
        p[0] = p[1]
    
    # OPEN commands
    def p_open_command(self, p):
        """open_command : OPEN app_name
                        | OPEN IDENTIFIER"""
        app = p[2] if isinstance(p[2], str) else p[2]
        p[0] = actions.execute_open(app)
    
    def p_app_name(self, p):
        """app_name : CHROME
                    | NOTEPAD
                    | CALCULATOR
                    | EXPLORER
                    | WORD"""
        p[0] = p[1].lower()
    
    # CLOSE commands
    def p_close_command(self, p):
        """close_command : CLOSE IDENTIFIER
                         | CLOSE app_name"""
        app = p[2] if isinstance(p[2], str) else p[2]
        p[0] = actions.execute_close(app)
    
    # PLAY commands
    def p_play_command(self, p):
        """play_command : PLAY MUSIC
                        | PLAY VIDEO
                        | PLAY IDENTIFIER"""
        target = p[2].lower() if len(p) > 2 else "music"
        p[0] = actions.execute_play(target)
    
    # PAUSE command
    def p_pause_command(self, p):
        """pause_command : PAUSE
                         | PAUSE MUSIC"""
        p[0] = actions.execute_pause()
    
    # STOP command
    def p_stop_command(self, p):
        """stop_command : STOP
                        | STOP MUSIC"""
        p[0] = actions.execute_stop()
    
    # NEXT command
    def p_next_command(self, p):
        """next_command : NEXT
                        | NEXT MUSIC"""
        p[0] = actions.execute_next()
    
    # PREVIOUS command
    def p_previous_command(self, p):
        """previous_command : PREVIOUS
                            | PREVIOUS MUSIC"""
        p[0] = actions.execute_previous()
    
    # DELETE commands
    def p_delete_command(self, p):
        """delete_command : DELETE FILE IDENTIFIER
                          | DELETE FOLDER IDENTIFIER
                          | DELETE IDENTIFIER"""
        if len(p) == 4:
            target_type = p[2].lower()
            target_name = p[3]
        else:
            target_type = "file"
            target_name = p[2]
        p[0] = actions.execute_delete(target_name, target_type)
    
    # CREATE commands
    def p_create_command(self, p):
        """create_command : CREATE FOLDER IDENTIFIER
                          | CREATE FILE IDENTIFIER
                          | CREATE IDENTIFIER"""
        if len(p) == 4:
            target_type = p[2].lower()
            target_name = p[3]
        else:
            target_type = "folder"
            target_name = p[2]
        p[0] = actions.execute_create(target_name, target_type)
    
    # SEARCH commands
    def p_search_command(self, p):
        """search_command : SEARCH GOOGLE FOR query
                          | SEARCH YOUTUBE FOR query
                          | SEARCH FOR query"""
        if len(p) == 5:
            platform = p[2].lower()
            query = p[4]
        else:
            platform = "google"
            query = p[3]
        p[0] = actions.execute_search(query, platform)
    
    def p_query(self, p):
        """query : IDENTIFIER
                 | query IDENTIFIER"""
        if len(p) == 2:
            p[0] = str(p[1])
        else:
            p[0] = str(p[1]) + " " + str(p[2])
    
    # SHUTDOWN command
    def p_shutdown_command(self, p):
        """shutdown_command : SHUTDOWN
                            | SHUTDOWN COMPUTER"""
        p[0] = actions.execute_shutdown()
    
    # RESTART command
    def p_restart_command(self, p):
        """restart_command : RESTART
                           | RESTART COMPUTER"""
        p[0] = actions.execute_restart()
    
    # SCREENSHOT command
    def p_screenshot_command(self, p):
        """screenshot_command : SCREENSHOT
                              | SCREENSHOT IDENTIFIER"""
        filename = p[2] if len(p) > 2 else None
        p[0] = actions.execute_screenshot(filename)
    
    # VOLUME commands
    def p_volume_command(self, p):
        """volume_command : VOLUME UP
                          | VOLUME DOWN
                          | MUTE
                          | UNMUTE"""
        if len(p) == 3:
            action = p[2].lower()
        else:
            action = p[1].lower()
        p[0] = actions.execute_volume(action)
    
    # TIME command
    def p_time_command(self, p):
        """time_command : TIME"""
        p[0] = actions.execute_time()
    
    # DATE command
    def p_date_command(self, p):
        """date_command : DATE"""
        p[0] = actions.execute_date()
    
    # WEATHER command
    def p_weather_command(self, p):
        """weather_command : WEATHER"""
        p[0] = actions.execute_weather()
    
    # Error rule for syntax errors
    def p_error(self, p):
        if p:
            error_msg = f"Syntax error at token '{p.value}' (type: {p.type})"
            print(error_msg)
            self.result = {"success": False, "message": error_msg}
        else:
            error_msg = "Syntax error: unexpected end of input"
            print(error_msg)
            self.result = {"success": False, "message": error_msg}
    
    def parse(self, data):
        """Parse the input command"""
        try:
            self.result = self.parser.parse(data, lexer=self.lexer)
            return self.result
        except Exception as e:
            return {"success": False, "message": f"Parser error: {str(e)}"}


# Test function for standalone execution
if __name__ == "__main__":
    parser = VoiceCommandParser()
    
    test_commands = [
        "open chrome",
        "play music",
        "pause",
        "next",
        "create folder Projects",
        "delete file report.docx",
        "search google for python tutorials",
        "shutdown computer",
        "screenshot",
        "volume up",
        "time",
    ]
    
    print("=" * 60)
    print("VOICE COMMAND PARSER - TEST OUTPUT")
    print("=" * 60)
    
    for cmd in test_commands:
        print(f"\n[Command]: {cmd}")
        result = parser.parse(cmd)
        if result:
            print(f"[Result]: {result}")