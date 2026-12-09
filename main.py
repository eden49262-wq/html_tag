
import sys
from tokenizer import tokenize
from checker import validate


def main():

    if len(sys.argv) != 2:
        print("Usage: python main.py <html_file>")
        return

    file_path = sys.argv[1]

    if not file_path.lower().endswith(".html"):
        print("Error: Please provide an HTML file.")
        return

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            source = file.read()

        tokens = tokenize(source)

        validate(tokens)

        print("Valid HTML under the assignment rules")

    except (OSError, UnicodeError) as error:
        print(f"Error reading file: {error}")

    except ValueError as error:
        print(error)


if __name__ == "__main__":
    main()
