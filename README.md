# HTML File Validator

## Project Description

This project is a command-line HTML validator developed using Python. It reads an HTML file, recognizes HTML tags, comments, text, and doctype, and checks whether the document follows the given assignment rules.

The program uses a Stack data structure to check whether HTML tags are opened and closed in the correct order.

## Project Structure

```text
html_tag/
│
├── main.py
├── stack.py
├── tokenizer.py
├── checker.py
├── README.md
│
└── test_files/
    ├── valid.html
    └── invalid.html
```

## Features

- Reads HTML files using UTF-8 encoding.
- Accepts an HTML file path through command-line arguments.
- Recognizes opening tags, closing tags, text, comments, and doctype.
- Tracks line numbers to identify errors.
- Uses a custom Stack implementation.
- Checks the correct order of opening and closing tags.
- Supports HTML void elements such as `br`, `hr`, `img`, `meta`, `link`, and `input`.
- Checks the required HTML document structure.
- Reports errors with their corresponding line numbers.

## Stack Implementation

The Stack class is implemented using a Python array.

It provides four operations:

- `push()`: Adds an element to the stack.
- `pop()`: Removes the top element.
- `peek()`: Returns the top element without removing it.
- `is_empty()`: Checks whether the stack is empty.

The stack follows the LIFO (Last In, First Out) principle.

## Requirements

- Python 3 installed on your computer.
- Visual Studio Code or another code editor.

No external Python libraries are required.

## How to Run the Program

1. Open the project folder in Visual Studio Code.
2. Open the terminal in the project directory.
3. Run the program using the following command:

```bash
python main.py test_files/valid.html
```

To check an invalid HTML file, run:

```bash
python main.py test_files/invalid.html
```

## Example Output

For a valid HTML file:

```text
Valid HTML under the assignment rules
```

For an invalid HTML file:

```text
Line 7: Expected </p>, found </body>
```

## Technologies Used

- Python
- Stack Data Structure
- File Handling
- String Operations
- Command-Line Arguments

## Conclusion

This project demonstrates the use of the Stack data structure in validating HTML documents. It also provides practical experience with file handling, string processing, tokenization, and error detection using Python.