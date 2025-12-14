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
        else:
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
        self.match('KEYWORD')
        self.condition()
        self.match('KEYWORD')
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

    tokens = []

    with open("output0.txt", "r") as f:
        for line in f:
            line = line.strip()
            if line.startswith("(") and line.endswith(")"):
                token = eval(line)
                tokens.append(token)

    with open("output.txt", "w") as out:
        out.write("PHASE 2 OUTPUT (SYNTAX ANALYSIS)\n\n")
        out.write("Token\tLexeme\n")
        out.write("----------------------\n")

        for t in tokens:
            out.write(f"{t[0]}\t{t[1]}\n")

        out.write("\nResult:\n")
        try:
            parser = Parser(tokens)
            parser.parse()
            out.write("Syntax Analysis Successful\n")
        except SyntaxError as e:
            out.write(f"Syntax Error: {e}\n")
