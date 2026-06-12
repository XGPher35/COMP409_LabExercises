def evaluate_string_state(stream):
    # Immediate validation checks
    if not stream or len(stream) < 2 or 'e' in stream:
        return "INVALID"
        
    for char in stream:
        if char not in {'a', 'b'}:
            return "INVALID"

    # State Machine approach matching: (a(b+a)*b) + (b(a+b)*a)
    # State 0 = Start
    # State 1 = Started with 'a'
    # State 2 = Started with 'b'
    state = 0
    
    for char in stream:
        if state == 0:
            if char == 'a': state = 1
            elif char == 'b': state = 2
        elif state == 1:
            # Stays in state 1 on 'a', but 'b' looks like a valid ending
            # We track if it ends on a 'b'
            pass 
        elif state == 2:
            # Stays in state 2 on 'b', but 'a' looks like a valid ending
            pass

    # Final verdict based on actual layout rules
    if stream[0] == 'a' and stream[-1] == 'b':
        return "VALID"
    elif stream[0] == 'b' and stream[-1] == 'a':
        return "VALID"
    
    return "INVALID"

def main():
    while True:
        try:
            inp = input("Enter test string: ").strip()
            print(evaluate_string_state(inp))
        except (KeyboardInterrupt, EOFError):
            break

if __name__ == "__main__":
    main()