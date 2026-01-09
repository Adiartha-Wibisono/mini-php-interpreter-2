import ply.yacc as yacc
from lexer import tokens

# =========================
# RUNTIME STORAGE
# =========================
vars = {}
output = []

# =========================
# HELPER
# =========================
def execute_block(statements):
    for stmt in statements:
        stmt()

# =========================
# GRAMMAR
# =========================
def p_program(p):
    'program : PHPSTART statements PHPEND'
    p[0] = p[2]

def p_statements_multi(p):
    'statements : statements statement'
    p[0] = p[1] + [p[2]]

def p_statements_single(p):
    'statements : statement'
    p[0] = [p[1]]

# -------- ASSIGN --------
def p_statement_assign(p):
    'statement : VAR EQUALS NUMBER SEMICOLON'
    var_name = p[1]
    value = p[3]

    def stmt():
        vars[var_name] = value

    p[0] = stmt

# -------- PRINT --------
def p_statement_print(p):
    'statement : PRINT STRING DOT VAR SEMICOLON'
    text = p[2]
    var_name = p[4]

    def stmt():
        output.append(text + str(vars.get(var_name, 0)))

    p[0] = stmt

# -------- IF --------
def p_statement_if(p):
    'statement : IF VAR GT VAR LBRACE statements RBRACE'
    left = p[2]
    right = p[4]
    if_block = p[6]

    def stmt():
        if vars.get(left, 0) > vars.get(right, 0):
            execute_block(if_block)

    p[0] = stmt

# -------- IF ELSE --------
def p_statement_if_else(p):
    'statement : IF VAR GT VAR LBRACE statements RBRACE ELSE LBRACE statements RBRACE'
    left = p[2]
    right = p[4]
    if_block = p[6]
    else_block = p[10]

    def stmt():
        if vars.get(left, 0) > vars.get(right, 0):
            execute_block(if_block)
        else:
            execute_block(else_block)

    p[0] = stmt

# =========================
# ERROR
# =========================
def p_error(p):
    raise SyntaxError("Syntax Error")

# =========================
# BUILD PARSER
# =========================
parser = yacc.yacc()

# =========================
# RUN
# =========================
def run(code):
    vars.clear()
    output.clear()

    statements = parser.parse(code)
    execute_block(statements)

    return output
