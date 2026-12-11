
from stack import Stack


VOID_TAGS = {
    "br", "hr", "img", "meta", "link", "input"
}


def validate(tokens):
    stack = Stack()

    has_doctype = False
    has_root = False
    root_closed = False

    root_children = []

    for token in tokens:
        kind, value, line, self_closing = token

        # to Ignore comments cuz they has no effectin html
        if kind == "COMMENT":
            continue

        # to Check text and validate it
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

        
        # to Check  the doctype
        if kind == "DOCTYPE":
            if has_doctype:
                raise ValueError(
                    f"Line {line}: Duplicate doctype"
                )

            if has_root:
                raise ValueError(
                    f"Line {line}: Doctype must come before html"
                )

            has_doctype = True
            continue

        # to Check the existance of opening tags
        if kind == "START":
            name = value

            if root_closed:
                raise ValueError(
                    f"Line {line}: Element after html root"
                )

            if not has_doctype:
                raise ValueError(
                    f"Line {line}: Doctype must come before html"
                )

            # Start the HTML root elements
            if stack.is_empty():

                if not has_root or name != "html":
                    raise ValueError(
                        f"Line {line}: Expected <html> root"
                    )

                if self_closing:
                    raise ValueError(
                        f"Line {line}: html cannot be self-closing"
                    )

                has_root = True
                stack.push((name, line))
                continue

            # Check the two direct children of html which exist in the code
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

            # Structural tags which does not exist elsewhere
            if name in {"html", "head", "body"}:
                raise ValueError(
                    f"Line {line}: Structural tag in wrong position"
                )

            # Void elements do not enter the stack
            if name in VOID_TAGS:
                continue

            # common tags must have closing tags
            if self_closing:
                raise ValueError(
                    f"Line {line}: <{name}/> is not allowed"
                )

            stack.push((name, line))

        # Check  the closing tags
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

    # Check if unclosed tags
    if not stack.is_empty(): 
        name, opening_line = stack.peek()

        raise ValueError(
            f"Line {opening_line}: Unclosed <{name}> tag"
        )

    if not has_doctype:
        raise ValueError("Line 1: Missing <!DOCTYPE html>")

    if not has_root:
        raise ValueError("Line 1: Missing <html> root")

    if not root_closed:
        raise ValueError("HTML root is not properly closed")

    return True
