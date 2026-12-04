#!/usr/bin/env python3
import os

LINE = "my server bill is higher than my rent; i pay the universe for uptime like a landlord paying for my own existence."

def main():
    output_dir = os.getenv('MAKEFUN_OUTPUT_DIR', os.path.dirname(__file__))
    os.makedirs(output_dir, exist_ok=True)
    file_path = os.path.join(output_dir, 'entry.txt')
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
