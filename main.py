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

# ---------------- PHASE 1 ----------------
def lexer(code):
    pos = 0
    tokens = []
    errors = []

    mo = get_token(code, pos)
    while mo:
        kind = mo.lastgroup
        value = mo.group()

        if kind == 'NUMBER':
            tokens.append(('NUMBER', value))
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
            errors.append(f"Lexical error: {value!r} at position {pos}")

        pos = mo.end()
        mo = get_token(code, pos)

    return tokens, errors


# ---------------- PHASE 2 ----------------
class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def current(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def match(self, expected):
        tok = self.current()
        if tok and tok[0] == expected:
            self.pos += 1
            return
        raise SyntaxError(f"Expected {expected}, found {tok}")

    def parse(self):
        while self.pos < len(self.tokens):
            self.statement()

    def statement(self):
        tok = self.current()
        if tok[1] == 'int':
            self.declaration()
        elif tok[1] == 'if':
            self.if_stmt()
        else:
            self.assignment()

    def declaration(self):
        self.match('KEYWORD')
        self.match('ID')
        self.match('ASSIGN')
        self.expression()
        self.match('END')

    def assignment(self):
        self.match('ID')
        self.match('ASSIGN')
        self.expression()
        self.match('END')

    def if_stmt(self):
        self.match('KEYWORD')   # if
        self.condition()
        self.match('KEYWORD')   # return
        self.match('ID')
        self.match('END')

    def condition(self):
        self.expression()
        self.match('RELOP')
        self.expression()

    def expression(self):
        self.term()
        while self.current() and self.current()[0] == 'OP':
            self.match('OP')
            self.term()

    def term(self):
        tok = self.current()
        if tok and tok[0] in {'ID', 'NUMBER'}:
            self.pos += 1
        else:
            raise SyntaxError(f"Invalid term {tok}")


# ---------------- MAIN ----------------
if __name__ == "__main__":
    with open("input.txt", "r") as f:
        code = f.read()

    tokens, lex_errors = lexer(code)

    with open("output.txt", "w") as out:
        out.write("PHASE 1 OUTPUT (TOKENS)\n")
        for t in tokens:
            out.write(str(t) + "\n")

        if lex_errors:
            out.write("\nLexical Errors:\n")
            for e in lex_errors:
                out.write(e + "\n")
        else:
            out.write("\nPHASE 2 OUTPUT (SYNTAX ANALYSIS)\n")
            try:
                parser = Parser(tokens)
                parser.parse()
                out.write("Syntax Analysis Successful\n")
            except SyntaxError as e:
                out.write(f"Syntax Error: {e}\n")
