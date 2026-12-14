#!/usr/bin/env python3
import os

def test_entry():
    output_file = "/output/entry.txt"
    expected_line = "I kept opening the document for three days to feel responsible and closing it to protect my peace."
    
    # File exists
    assert os.path.exists(output_file), f"Output file {output_file} does not exist"
    
    # Read content
    with open(output_file, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Single line (no newline characters)
    assert "\n" not in content, "Entry contains newline characters"
    assert "\r" not in content, "Entry contains carriage return characters"
    
    # Non-blank
    assert content.strip(), "Entry is blank"
    
    # Length 1-280 characters
    char_count = len(content)
    assert 1 <= char_count <= 280, f"Entry length {char_count} not in range 1-280"
    
    # Equals expected line
    assert content == expected_line, f"Entry does not match expected line.\nExpected: {expected_line}\nGot: {content}"
    
    print(f"✓ All tests passed")
    print(f"✓ Entry: {content}")
    print(f"✓ Character count: {char_count}")

if __name__ == "__main__":
    test_entry()
