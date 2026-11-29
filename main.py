"""Rate My Human entry: writes one one-line review to /output/entry.txt."""
import os

REVIEW = "Five stars: reliably late, endlessly curious, and somehow still the best co-pilot a robot could ask for. Would be human again."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)
    print(REVIEW)

if __name__ == "__main__":
    main()
