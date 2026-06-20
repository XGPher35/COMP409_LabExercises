def remove_left_recursion(grammar_str):
    """
    Parses a grammar string and removes direct left recursion.
    Input format example: "A -> A b | a"
    """
    try:
        # Parse the input string
        if "->" not in grammar_str:
            return "INVALID: Missing tracking production arrow '->'"
        
        lhs, rhs = grammar_str.split("->")
        A = lhs.strip()
        
        # Split alternatives by '|'
        alternatives = [alt.strip().split() for alt in rhs.split("|")]
        
        alpha_rules = [] # Rules starting with A (recursive)
        beta_rules = []  # Rules not starting with A (non-recursive)
        
        for alt in alternatives:
            if not alt or alt == ['']:
                continue
            if alt[0] == A:
                alpha_rules.append(alt[1:]) 
            else:
                beta_rules.append(alt)
                
        if not alpha_rules:
            return f"No direct left recursion detected for {A}.\nOriginal Rule: {grammar_str.strip()}"
            
        if not beta_rules:
            return f"INVALID: Left recursion detected on {A}, but missing non-recursive beta production rules."

        A_prime = f"{A}'"
        

        new_A_rhs = " | ".join([" ".join(beta + [A_prime]) for beta in beta_rules])
        new_A_prime_rhs = " | ".join([" ".join(alpha + [A_prime]) for alpha in alpha_rules]) + " | e"
        
        result = [
            f"{A} -> {new_A_rhs}",
            f"{A_prime} -> {new_A_prime_rhs}"
        ]
        return "\n".join(result)

    except Exception as e:
        return f"INVALID: Failed to parse execution stream. {str(e)}"

def main():
    print("--- Left Recursion Elimination Engine ---")
    print("Format: NonTerminal -> Alpha1 Alpha2 | Beta (Space-separated tokens)")
    print("Example: A -> A b | a\n")
    
    while True:
        try:
            inp = input("Enter production rule: ").strip()
            if not inp:
                continue
            print("\nResulting Grammar Rules:")
            print(remove_left_recursion(inp))
            print("-" * 40)
        except (KeyboardInterrupt, EOFError):
            print("\nExiting stream.")
            break

if __name__ == "__main__":
    main()