
from stack import Stack


VOID_TAGS = {
    "br", "hr", "img", "meta", "link", "input"
}


def validate(tokens):
    stack = Stack()

    doctype_seen = False
    root_seen = False
    root_closed = False

    root_children = []

    for token in tokens:
        kind, value, line, self_closing = token

        # Ignore comments
        if kind == "COMMENT":
            continue

        # Check text
        if kind == "TEXT":
            if stack.is_empty():
                if value.strip():
                    raise ValueError(
                        f"Line {line}: Text outside HTML root"
                    )

            elif stack.peek()[0] == "html":
                if value.strip():
                    raise ValueError(
                        f"Line {line}: Text directly inside html is not allowed"
                    )

            continue

        # Check doctype
        if kind == "DOCTYPE":
            if doctype_seen:
                raise ValueError(
                    f"Line {line}: Duplicate doctype"
                )

            if root_seen:
                raise ValueError(
                    f"Line {line}: Doctype must come before html"
                )

            doctype_seen = True
            continue

        # Check opening tags
        if kind == "START":
            name = value

            if root_closed:
                raise ValueError(
                    f"Line {line}: Element after html root"
                )

            if not doctype_seen:
                raise ValueError(
                    f"Line {line}: Doctype must come before html"
                )

            # Start the HTML root
            if stack.is_empty():

                if root_seen or name != "html":
                    raise ValueError(
                        f"Line {line}: Expected <html> root"
                    )

                if self_closing:
                    raise ValueError(
                        f"Line {line}: html cannot be self-closing"
                    )

                root_seen = True
                stack.push((name, line))
                continue

            # Check the two direct children of html
            if stack.peek()[0] == "html":

                if name == "head" and len(root_children) == 0:
                    root_children.append("head")

                elif name == "body" and root_children == ["head"]:
                    root_children.append("body")

                else:
                    raise ValueError(
                        f"Line {line}: Expected <head> or <body> in the correct order"
                    )

                if self_closing:
                    raise ValueError(
                        f"Line {line}: Structural tags need closing tags"
                    )

                stack.push((name, line))
                continue

            # Structural tags cannot appear elsewhere
            if name in {"html", "head", "body"}:
                raise ValueError(
                    f"Line {line}: Structural tag in wrong position"
                )

            # Void elements do not enter the stack
            if name in VOID_TAGS:
                continue

            # Ordinary tags must have closing tags
            if self_closing:
                raise ValueError(
                    f"Line {line}: <{name}/> is not allowed"
                )

            stack.push((name, line))

        # Check closing tags
        elif kind == "END":

            name = value

            if stack.is_empty():
                raise ValueError(
                    f"Line {line}: Unexpected </{name}>"
                )

            top = stack.peek()
            expected = top[0]

            if name != expected:
                raise ValueError(
                    f"Line {line}: Expected </{expected}>, found </{name}>"
                )

            stack.pop()

            if name == "html":

                if root_children != ["head", "body"]:
                    raise ValueError(
                        f"Line {line}: html must contain head followed by body"
                    )

                root_closed = True

    # Check for unclosed tags
    if not stack.is_empty():
        name, opening_line = stack.peek()

        raise ValueError(
            f"Line {opening_line}: Unclosed <{name}> tag"
        )

    if not doctype_seen:
        raise ValueError("Line 1: Missing <!DOCTYPE html>")

    if not root_seen:
        raise ValueError("Line 1: Missing <html> root")

    if not root_closed:
        raise ValueError("HTML root is not properly closed")

    return True
