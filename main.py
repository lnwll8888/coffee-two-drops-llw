import os

SENTENCE = "To the hero who left exactly two drops in the shared pot: we've named them, photographed them, and will be serving them at your farewell party."

def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
