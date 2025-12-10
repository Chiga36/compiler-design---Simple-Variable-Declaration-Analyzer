from lexer import TokenType, Token

class SymbolTable:
    def __init__(self):
        self.symbols = {}
    
    def declare(self, name, var_type, line):
        if name in self.symbols:
            raise SemanticError(f"Variable '{name}' already declared at line {self.symbols[name]['line']}")
        self.symbols[name] = {
            'type': var_type,
            'line': line,
            'initialized': False
        }
    
    def lookup(self, name):
        return self.symbols.get(name)
    
    def display(self):
        print("\n=== Symbol Table ===")
        print(f"{'Variable':<15} {'Type':<10} {'Line':<10}")
        print("-" * 35)
        for name, info in self.symbols.items():
            print(f"{name:<15} {info['type']:<10} {info['line']:<10}")

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0
        self.current_token = self.tokens[0]
        self.symbol_table = SymbolTable()
    
    def advance(self):
        self.position += 1
        if self.position < len(self.tokens):
            self.current_token = self.tokens[self.position]
    
    def expect(self, token_type):
        if self.current_token.type == token_type:
            token = self.current_token
            self.advance()
            return token
        else:
            raise SyntaxError(f"Expected {token_type}, got {self.current_token.type} at line {self.current_token.line}")
    
    def parse(self):
        while self.current_token.type != TokenType.EOF:
            self.declaration()
        return self.symbol_table
    
    def declaration(self):
        # Check for data type
        if self.current_token.type in [TokenType.INT, TokenType.FLOAT, TokenType.STRING, TokenType.BOOL]:
            var_type = self.current_token.value
            line = self.current_token.line
            self.advance()
            
            # Get identifier
            identifier = self.expect(TokenType.IDENTIFIER)
            
            # Add to symbol table
            self.symbol_table.declare(identifier.value, var_type, line)
            
            # Check for initialization
            if self.current_token.type == TokenType.ASSIGN:
                self.advance()
                value = self.expect(TokenType.NUMBER)
                self.symbol_table.symbols[identifier.value]['initialized'] = True
            
            # Expect semicolon
            self.expect(TokenType.SEMICOLON)
        else:
            raise SyntaxError(f"Expected data type declaration at line {self.current_token.line}")

class SemanticError(Exception):
    pass