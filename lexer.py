import re
from enum import Enum

class TokenType(Enum):
    # Data types
    INT = "int"
    FLOAT = "float"
    STRING = "string"
    BOOL = "bool"
    
    # Others
    IDENTIFIER = "IDENTIFIER"
    ASSIGN = "="
    NUMBER = "NUMBER"
    SEMICOLON = ";"
    EOF = "EOF"

class Token:
    def __init__(self, type, value, line):
        self.type = type
        self.value = value
        self.line = line
    
    def __repr__(self):
        return f"Token({self.type}, {self.value}, line={self.line})"

class Lexer:
    def __init__(self, source_code):
        self.source = source_code
        self.position = 0
        self.line = 1
        self.tokens = []
        
        # Keywords
        self.keywords = {
            'int': TokenType.INT,
            'float': TokenType.FLOAT,
            'string': TokenType.STRING,
            'bool': TokenType.BOOL
        }
    
    def tokenize(self):
        while self.position < len(self.source):
            self.skip_whitespace()
            
            if self.position >= len(self.source):
                break
            
            # Check for newline
            if self.source[self.position] == '\n':
                self.line += 1
                self.position += 1
                continue
            
            # Check for comments
            if self.source[self.position:self.position+2] == '//':
                self.skip_comment()
                continue
            
            # Check for identifiers or keywords
            if self.source[self.position].isalpha() or self.source[self.position] == '_':
                self.tokens.append(self.read_identifier())
                continue
            
            # Check for numbers
            if self.source[self.position].isdigit():
                self.tokens.append(self.read_number())
                continue
            
            # Check for operators and symbols
            if self.source[self.position] == '=':
                self.tokens.append(Token(TokenType.ASSIGN, '=', self.line))
                self.position += 1
                continue
            
            if self.source[self.position] == ';':
                self.tokens.append(Token(TokenType.SEMICOLON, ';', self.line))
                self.position += 1
                continue
            
            # Unknown character
            raise SyntaxError(f"Unknown character '{self.source[self.position]}' at line {self.line}")
        
        self.tokens.append(Token(TokenType.EOF, None, self.line))
        return self.tokens
    
    def skip_whitespace(self):
        while self.position < len(self.source) and self.source[self.position] in ' \t\r':
            self.position += 1
    
    def skip_comment(self):
        while self.position < len(self.source) and self.source[self.position] != '\n':
            self.position += 1
    
    def read_identifier(self):
        start = self.position
        while self.position < len(self.source) and (self.source[self.position].isalnum() or self.source[self.position] == '_'):
            self.position += 1
        
        value = self.source[start:self.position]
        token_type = self.keywords.get(value, TokenType.IDENTIFIER)
        return Token(token_type, value, self.line)
    
    def read_number(self):
        start = self.position
        has_dot = False
        
        while self.position < len(self.source) and (self.source[self.position].isdigit() or self.source[self.position] == '.'):
            if self.source[self.position] == '.':
                if has_dot:
                    raise SyntaxError(f"Invalid number format at line {self.line}")
                has_dot = True
            self.position += 1
        
        value = self.source[start:self.position]
        return Token(TokenType.NUMBER, value, self.line)
