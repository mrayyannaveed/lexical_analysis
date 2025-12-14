import re

token_specification = [
    ('RELOP',    r'==|[<>]=?'),
    ('NUMBER',   r'\d+'),
    ('ID',       r'[A-Za-z_]\w*'),
    ('ASSIGN',   r'='),
    ('END',      r';'),
    ('OP',       r'[+\-*/]'),
    ('NEWLINE',  r'\n'),
    ('SKIP',     r'[ \t]+'),
    ('MISMATCH', r'.'),
]

tok_regex = '|'.join(f'(?P<{name}>{pattern})' for name, pattern in token_specification)
get_token = re.compile(tok_regex).match

keywords = {'int', 'if', 'while', 'return'}

def lexer(code):
    pos = 0
    tokens = []
    errors = []

    mo = get_token(code, pos)
    while mo:
        kind = mo.lastgroup
        value = mo.group()

        if kind == 'NUMBER':
            tokens.append(('NUMBER', int(value)))
        elif kind == 'ID':
            if value in keywords:
                tokens.append(('KEYWORD', value))
            else:
                tokens.append(('ID', value))
        elif kind in {'ASSIGN', 'END', 'OP', 'RELOP'}:
            tokens.append((kind, value))
        elif kind in {'SKIP', 'NEWLINE'}:
            pass
        elif kind == 'MISMATCH':
            errors.append((pos, value))

        pos = mo.end()
        mo = get_token(code, pos)

    return tokens, errors


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        code = f.read()

    tokens, errors = lexer(code)

    with open("output0.txt", "w") as out:
        out.write("Tokens:\n")
        for t in tokens:
            out.write(f"{t}\n")

        out.write("\nErrors:\n")
        if errors:
            for loc, val in errors:
                out.write(f"Unexpected character {val!r} at position {loc}\n")
        else:
            out.write("No errors\n")
