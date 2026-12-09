# HTML File Validator

## Project Description

The project describes about an HTML validator developed using Python stack rules. It acceps and then reads an HTML file, knows an HTML tags, comments, text, and doctype, and tests whether the document or file is given in required form.

This program uses a Stack data structure to test whether HTML tags are opened and closed in the required order order.

## Project stracture overview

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

## main work Features

- Reads HTML files .
- Accepts an HTML file path .
- knows opening tags, closing tags, text, comments, and doctype.
- follows line numbers to identify errors.
- Uses a custom Stack implementation not just built in.
- Checks correct placement order of opening and closing tags.
- Supports an HTML void elements such as `br`, `hr`, `img`, `meta`, `link`, and `input`.
- knows and tests the required HTML document structure.
- Reports errors with their  line numbers.

## Stack Implementation

The Stack class is implemented by using a Python array.

It has four operations:

- `push()`: Adds an element to the stack.
- `pop()`: Removes the top element.
- `peek()`: Returns the top element without removing it.
- `is_empty()`: Checks whether the stack is empty.

The stack follows the LIFO  principle.


## How to Run the Program

1. Open the project folder in Visual Studio Code.
2. Open the terminal .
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

This project trys to show the use of the Stack data structure in checking HTML documents. It also try to give real time experience with file handling, string processing, tokenization, and error detection using Python.