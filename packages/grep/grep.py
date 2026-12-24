
import sys
import re

def main():
    if len(sys.argv) < 3:
        print("Usage: grep PATTERN FILE")
        return

    pattern = sys.argv[1]
    filename = sys.argv[2]

    try:
        with open(filename, "r", errors="replace") as file:
            for number, line in enumerate(file, 1):
                if re.search(pattern, line):
                    print(f"{number}: {line}", end="")
    except FileNotFoundError:
        print("grep: file not found:", filename)
    except Exception as error:
        print("grep:", error)

if __name__ == "__main__":
    main()
