"""
Lexer Module for Voice Command DSL Compiler
Uses PLY (Python Lex-Yacc) for lexical analysis
Tokenizes voice commands into meaningful tokens
"""

import ply.lex as lex


class VoiceCommandLexer:
    """
    Lexical analyzer for voice commands
    Defines tokens and patterns for command recognition
    """
    
    # List of token names - required by PLY
    tokens = (
        'OPEN',
        'CLOSE',
        'PLAY',
        'PAUSE',
        'STOP',
        'NEXT',
        'PREVIOUS',
        'DELETE',
        'CREATE',
        'SEARCH',
        'SHUTDOWN',
        'RESTART',
        'SCREENSHOT',
        'VOLUME',
        'UP',
        'DOWN',
        'MUTE',
        'UNMUTE',
        'TIME',
        'DATE',
        'WEATHER',
        'GOOGLE',
        'YOUTUBE',
        'FOR',
        'FOLDER',
        'FILE',
        'MUSIC',
        'VIDEO',
        'COMPUTER',
        'CHROME',
        'NOTEPAD',
        'CALCULATOR',
        'EXPLORER',
        'WORD',
        'IDENTIFIER',
        'NUMBER',
    )
    
    # Reserved keywords mapping
    reserved = {
        'open': 'OPEN',
        'close': 'CLOSE',
        'play': 'PLAY',
        'pause': 'PAUSE',
        'stop': 'STOP',
        'next': 'NEXT',
        'previous': 'PREVIOUS',
        'delete': 'DELETE',
        'remove': 'DELETE',
        'create': 'CREATE',
        'make': 'CREATE',
        'search': 'SEARCH',
        'shutdown': 'SHUTDOWN',
        'restart': 'RESTART',
        'screenshot': 'SCREENSHOT',
        'volume': 'VOLUME',
        'up': 'UP',
        'down': 'DOWN',
        'mute': 'MUTE',
        'unmute': 'UNMUTE',
        'time': 'TIME',
        'date': 'DATE',
        'weather': 'WEATHER',
        'google': 'GOOGLE',
        'youtube': 'YOUTUBE',
        'for': 'FOR',
        'folder': 'FOLDER',
        'file': 'FILE',
        'music': 'MUSIC',
        'song': 'MUSIC',
        'video': 'VIDEO',
        'computer': 'COMPUTER',
        'chrome': 'CHROME',
        'browser': 'CHROME',
        'notepad': 'NOTEPAD',
        'calculator': 'CALCULATOR',
        'calc': 'CALCULATOR',
        'explorer': 'EXPLORER',
        'word': 'WORD',
    }
    
    # Regular expression rules for simple tokens
    t_ignore = ' \t'  # Ignore spaces and tabs
    
    def t_NUMBER(self, t):
        r'\d+'
        t.value = int(t.value)
        return t
    
    def t_IDENTIFIER(self, t):
        r'[a-zA-Z_][a-zA-Z_0-9.]*'
        # Check if it's a reserved word
        t.type = self.reserved.get(t.value.lower(), 'IDENTIFIER')
        return t
    
    def t_newline(self, t):
        r'\n+'
        t.lexer.lineno += len(t.value)
    
    def t_error(self, t):
        """Error handling for illegal characters"""
        print(f"Illegal character '{t.value[0]}'")
        t.lexer.skip(1)
    
    def build(self, **kwargs):
        """Build the lexer"""
        self.lexer = lex.lex(module=self, **kwargs)
        return self.lexer
    
    def tokenize(self, data):
        """Tokenize input data and return list of tokens"""
        self.lexer.input(data)
        tokens = []
        while True:
            tok = self.lexer.token()
            if not tok:
                break
            tokens.append(tok)
        return tokens


# Test function for standalone execution
if __name__ == "__main__":
    # Create lexer instance
    lexer_instance = VoiceCommandLexer()
    lexer = lexer_instance.build()
    
    # Test commands
    test_commands = [
        "open chrome",
        "play music",
        "create folder Projects",
        "delete file report.docx",
        "search google for python tutorials",
        "shutdown computer",
        "take screenshot",
    ]
    
    print("=" * 60)
    print("VOICE COMMAND LEXER - TEST OUTPUT")
    print("=" * 60)
    
    for cmd in test_commands:
        print(f"\nCommand: {cmd}")
        print(f"Tokens: ", end="")
        tokens = lexer_instance.tokenize(cmd)
        for token in tokens:
            print(f"{token.type}({token.value}) ", end="")
        print()