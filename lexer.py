import ply.lex as lex

# =========================
# TOKEN LIST
# =========================
tokens = (
    'PHPSTART',
    'PHPEND',
    'IF',
    'ELSE',
    'PRINT',
    'VAR',
    'NUMBER',
    'STRING',
    'GT',
    'EQUALS',
    'LBRACE',
    'RBRACE',
    'SEMICOLON',
    'DOT'
)

# =========================
# SIMPLE TOKENS
# =========================
t_GT        = r'>'
t_EQUALS    = r'='
t_LBRACE    = r'\{'
t_RBRACE    = r'\}'
t_SEMICOLON = r';'
t_DOT       = r'\.'

t_ignore = ' \t'

# =========================
# KEYWORDS
# =========================
def t_PHPSTART(t):
    r'<\?php'
    return t

def t_PHPEND(t):
    r'\?>'
    return t

def t_IF(t):
    r'IF'
    return t

def t_ELSE(t):
    r'ELSE'
    return t

def t_PRINT(t):
    r'PRINT'
    return t

# =========================
# VARIABLES & LITERALS
# =========================
def t_VAR(t):
    r'\$[a-zA-Z_][a-zA-Z0-9_]*'
    return t

def t_STRING(t):
    r'"[^"\n]*"'
    t.value = t.value[1:-1]  # remove quotes
    return t

def t_NUMBER(t):
    r'\d+'
    t.value = int(t.value)
    return t

# =========================
# NEWLINES & ERRORS
# =========================
def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

def t_error(t):
    raise SyntaxError(f"Illegal character '{t.value[0]}'")

# =========================
# BUILD LEXER
# =========================
lexer = lex.lex()
