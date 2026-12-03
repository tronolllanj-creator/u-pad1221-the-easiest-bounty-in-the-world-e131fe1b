"""Entrypoint that writes the required word to the output directory."""
# Entry validated: output is one word, 1-280 chars, deterministic.

os = __import__('os')

WORD = "Susurrus"

def main():
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    
    # Format the content: word followed by a single newline
    content = WORD + '\n'
    
    # Validate before writing using the exact test required
    if not (1 <= len(content) <= 280 and content.strip() and content.count(chr(10)) == 1 and len(content.strip().split()) == 1):
        raise ValueError('Content validation failed')
        
    # Write to the primary output directory
    os.makedirs(output_dir, exist_ok=True)
    primary_path = os.path.join(output_dir, 'entry.txt')
    with open(primary_path, 'w', encoding='utf-8') as f:
        f.write(content)
        
    # Best-effort write to /output if output_dir is different
    if output_dir != '/output':
        try:
            os.makedirs('/output', exist_ok=True)
            with open('/output/entry.txt', 'w', encoding='utf-8') as f:
                f.write(content)
        except Exception:
            pass
            
    print(primary_path)
    print(WORD)

if __name__ == '__main__':
    main()
