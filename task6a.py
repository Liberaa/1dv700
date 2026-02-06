import sys

def compute_8bit_hash(text_line):
    hash_value = 0
    for character in text_line:
        hash_value = (hash_value + ord(character)) & 0xFF
    return hash_value

def main():
    if len(sys.argv) != 2:
        print("Usage: python hash_lines.py <input-file>", file=sys.stderr)
        return

    input_file = sys.argv[1]

    with open(input_file, "r", encoding="utf-8", errors="replace") as file:
        line_index = 1
        for text_line in file:
            text_line = text_line.rstrip("\n\r")
            bucket_index = compute_8bit_hash(text_line)
            print(f"{line_index:6d}  bucket={bucket_index:3d}  line={text_line}")
            line_index += 1

if __name__ == "__main__":
    main()
