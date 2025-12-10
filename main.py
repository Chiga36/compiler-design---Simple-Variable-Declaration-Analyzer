from lexer import Lexer
from parser import Parser, SemanticError

def analyze_code(source_code):
    print("Source Code:")
    print(source_code)
    print("\n" + "="*50)
    
    try:
        # Lexical Analysis
        lexer = Lexer(source_code)
        tokens = lexer.tokenize()
        
        print("\n=== Tokens ===")
        for token in tokens:
            if token.type.name != 'EOF':
                print(token)
        
        # Parsing and Semantic Analysis
        parser = Parser(tokens)
        symbol_table = parser.parse()
        
        # Display Symbol Table
        symbol_table.display()
        
        print("\n✓ Analysis completed successfully!")
        
    except (SyntaxError, SemanticError) as e:
        print(f"\n✗ Error: {e}")
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")

if __name__ == "__main__":
    # Test code
    test_code = """
        int myVar = 100;
        float price = 99.99;
        """

    
    analyze_code(test_code)
    
    # Test duplicate declaration error
    print("\n\n" + "="*50)
    print("Testing duplicate declaration:")
    print("="*50)
    
    error_code = """
    int x = 10;
    float x;
    """
    
    analyze_code(error_code)
    
    # Interactive mode
    user_code = input("\nEnter your code (use \\n for newlines):\n")
    user_code = user_code.replace('\\n', '\n')
    analyze_code(user_code)

