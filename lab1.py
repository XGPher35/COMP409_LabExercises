def custom_lexical_analyzer():
    # Token classification values
    KEYWORDS = {"int", "float", "while", "if", "else", "return"}
    OPERATORS = {"=", "!=", "==", "+", "-", "*", "/"}
    DELIMITERS = {";", "(", ")", "{", "}"}

    filename = "File.txt"
    
    with open(filename, "r") as f:
        source_code = f.read()

    # Padding delimiters and operators with spaces to make splitting easy
    padded_code = source_code
    for d in DELIMITERS:
        padded_code = padded_code.replace(d, f" {d} ")
    
    # Masking composite operators (like != or ==)
    padded_code = padded_code.replace("! =", "!=")
    padded_code = padded_code.replace("= =", "==")

    # Extracting individual lexeme chunks
    lexemes = padded_code.split()

    print("=" * 45)
    print(f"| {'LEXEME':<18} | {'TOKEN TYPE':<18} |")
    print("=" * 45)

    for item in lexemes:
        # Checking for numeric constants (including floating points)
        if item.replace('.', '', 1).isdigit():
            token = "NUMBER"
        elif item in KEYWORDS:
            token = "KEYWORD"
        elif item in OPERATORS:
            token = "OPERATOR"
        elif item in DELIMITERS:
            token = "DELIMITER"
        # Starting with a letter/underscore is a valid identifier
        elif item[0].isalpha() or item[0] == '_':
            token = "IDENTIFIER"
        else:
            token = "UNKNOWN"

        print(f"| {item:<18} | {token:<18} |")
        
    print("=" * 45)

if __name__ == "__main__":
    custom_lexical_analyzer()