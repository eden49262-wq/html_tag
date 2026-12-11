
def find_tag_end(source, start, line):
    quote = None
    i = start + 1

    while i < len(source):
        char = source[i]

        if quote:
            if char == quote:
                quote = None
        elif char == '"' or char == "'":
            quote = char
        elif char == '>':
            return i

        i += 1

    raise ValueError(f"Line {line}: Unfinished tag")


def parse_name(content, position, line):
    start = position

    while position < len(content):
        char = content[position]

        if char.isalnum() or char in "-_:":
            position += 1
        else:
            break

    if start == position:
        raise ValueError(f"Line {line}: Missing tag name")

    return content[start:position], position


def parse_attributes(content, position, line):
    self_closing = False

    while position < len(content):
        while position < len(content) and content[position].isspace():
            position += 1

        if position == len(content):
            break

        if content[position] == '/':
            position += 1

            while position < len(content) and content[position].isspace():
                position += 1

            if position != len(content):
                raise ValueError(
                    f"Line {line}: Invalid tag ending"
                )

            self_closing = True
            break

        # Read or recognize attribute name
        start = position

        while position < len(content):
            char = content[position]

            if char.isspace() or char in "=/<>\"'":
                break

            position += 1

        if start == position:
            raise ValueError(
                f"Line {line}: Invalid attribute"
            )

        # Skip spaces after the attribute name
        while position < len(content) and content[position].isspace():
            position += 1

        # Check for attribute value
        if position < len(content) and content[position] == '=':
            position += 1

            while position < len(content) and content[position].isspace():
                position += 1

            if position >= len(content):
                raise ValueError(
                    f"Line {line}: Missing attribute value"
                )

            quote = content[position]

            if quote not in ('"', "'"):
                raise ValueError(
                    f"Line {line}: Attribute value must be quoted"
                )

            position += 1

            while position < len(content) and content[position] != quote:
                position += 1

            if position >= len(content):
                raise ValueError(
                    f"Line {line}: Unfinished attribute value"
                )

            position += 1

    return self_closing


def tokenize(source):
    tokens = []
    i = 0
    line = 1

    while i < len(source):

        # Recognize or identify normal text
        if source[i] != '<':
            start = i

            while i < len(source) and source[i] != '<':
                i += 1

            text = source[start:i]
            tokens.append(("TEXT", text, line, False))
            line += text.count('\n')
            continue

        start_line = line

        # Recognize or identify comments
        if source.startswith("<!--", i):
            end = source.find("-->", i + 4)

            if end == -1:
                raise ValueError(
                    f"Line {line}: Unfinished comment"
                )

            comment = source[i:end + 3]
            tokens.append(("COMMENT", comment, line, False))

            line += comment.count('\n')
            i = end + 3
            continue

        # Find the end  the tag, ignoring > inside thequotes
        end = find_tag_end(source, i, line)
        content = source[i + 1:end]

        # Recognize or identify doctype
        if content.startswith('!'):
            parts = content[1:].strip().lower().split()

            if parts != ["doctype", "html"]:
                raise ValueError(
                    f"Line {line}: Invalid doctype"
                )

            tokens.append(("DOCTYPE", "html", line, False))

        # Recognize or identify closing tags
        elif content.startswith('/'):
            name, position = parse_name(content, 1, line)

            while position < len(content) and content[position].isspace():
                position += 1

            if position != len(content):
                raise ValueError(
                    f"Line {line}: Invalid closing tag"
                )

            tokens.append(("END", name.lower(), line, False))

        # Recognize or identify opening tags
        else:
            name, position = parse_name(content, 0, line)

            self_closing = parse_attributes(
                content, position, line
            )

            tokens.append(
                ("START", name.lower(), line, self_closing)
            )

        markup = source[i:end + 1]
        line += markup.count('\n')
        i = end + 1

    return tokens
