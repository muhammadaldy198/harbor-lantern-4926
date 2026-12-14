#!/usr/bin/env python3
import os

def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    
    excuse = "I kept opening the document for three days to feel responsible and closing it to protect my peace."
    
    with open(f"{output_dir}/entry.txt", "w", encoding="utf-8") as f:
        f.write(excuse)
    
    print(excuse)

if __name__ == "__main__":
    main()
