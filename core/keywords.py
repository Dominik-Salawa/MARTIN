TK_int            = 10
TK_float          = 11
TK_char           = 12
TK_string         = 13
TK_bool           = 14

TK_const          = 20
#TK_unconst        = 21
#TK_unsigned       = 22
#TK_signed         = 23

TK_dot            = 30
TK_comma          = 31
TK_extended       = 32 # "..." is the TK

TK_brace_l        = 33
TK_brace_r        = 34
TK_bracket_l      = 35
TK_bracket_r      = 36
TK_parenthesis_l  = 37
TK_parenthesis_r  = 38


TK_if             = 40
TK_while          = 41
TK_for            = 42
#TK_loop           = 43

# Math operands
TK_plus           = 50
TK_minus          = 51
TK_divide         = 52
TK_times          = 53
TK_modulus        = 54
TK_pow            = 55

# Assigning
TK_assign         = 60
TK_plus_assign    = 61
TK_minus_assign   = 62
TK_divide_assign  = 63
TK_times_assign   = 64
TK_modulus_assign = 65
TK_pow_assign     = 66

# Logic
TK_gr_than        = 70
TK_le_than        = 71

TK_equal_to       = 72
TK_not_equal      = 73
TK_gr_equal       = 74
TK_le_equal       = 75

TK_and            = 80
TK_or             = 81
TK_not            = 82

# Values
TK_true           = 90
TK_false          = 91
TK_nil            = 92
TK_str_val        = 93
TK_char_val       = 94
TK_int_val        = 95
TK_float_val      = 96

# Other
TK_import         = 2
TK_identifier     = 1
TK_newline        = 0  # \n
TK_EOL            = -1 # ;
TK_EOF            = -2 # \0
TK_unknown        = -3

identifier_chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ_"
digits           = "0123456789"

def is_valid_identifier(token:str):
    if (not token[0] in identifier_chars): return False

    for char in token:
        if ((not char in identifier_chars) and (not char in digits)): return False 
    return True

def is_valid_int_val(token:str):
    for char in token:
        if (not char in digits): return False
    return True

def is_valid_flt_val(token:str):
    has_dot = False
    last_token = '\0'
    for char in token:
        if   (char == '.'):
            if (has_dot):
                return False    
            has_dot = True
        elif (not char in digits):
            if (char == '_' and not has_dot):
                continue
            return False
        last_token = char

    if (last_token == '.'): return False
    return True

def tk_to_string(TK:int):
    for _,key in enumerate(keywords):
        if (keywords[key] == TK):                            return key
    for _,key in enumerate(symbols): 
        if (symbols[key] == TK and TK != TK_newline):        return key
    for _,key in enumerate(operations): 
        if (operations[key] == TK):                          return key
    for _,key in enumerate(other_tk_types): 
        if (other_tk_types[key] == TK):                      return key
    raise Exception(f"Unknown Token: {TK}")

def string_to_tk(string:str):
    for _,key in enumerate(keywords):
        if (key == string):                      return keywords[key]
    for _,key in enumerate(symbols): 
        if (key == string):                      return symbols[key]
    for _,key in enumerate(operations): 
        if (key == string):                      return operations[key]
    for _,key in enumerate(other_tk_types): 
        if (key == string):                      return other_tk_types[key]
    raise Exception(f"Unknown String: {string}")

keywords = {
    "int":         TK_int,
    "float":       TK_float,
    "char":        TK_char,
    "string":      TK_string,
    "bool":        TK_bool,
    "const":       TK_const,
    
    "true":        TK_true,
    "false":       TK_false,
    "nil":         TK_nil,

    "if":          TK_if,
    "while":       TK_while,
    "for":         TK_for,
    #"loop":        TK_loop,

    "import":      TK_import,
}
symbols = {
    ".":           TK_dot,
    ",":           TK_comma,
    "\n":          TK_newline,
    "->":          TK_dot,

    ";":           TK_EOL,

    "{":           TK_brace_l,
    "}":           TK_brace_r,
    "[":           TK_bracket_l,
    "]":           TK_bracket_r,
    "(":           TK_parenthesis_l,
    ")":           TK_parenthesis_r,
}
operations = {
    "+":           TK_plus,
    "-":           TK_minus,
    "*":           TK_times,
    "/":           TK_divide,
    "%":           TK_modulus,
    "^":           TK_pow,

    "=":           TK_assign,
    "+=":          TK_plus_assign,
    "-=":          TK_minus_assign,
    "*=":          TK_times_assign,
    "/=":          TK_divide_assign,
    "%=":          TK_modulus_assign,
    "^=":          TK_pow_assign,

    "!":           TK_not,

    "==":          TK_equal_to,
    "!=":          TK_not_equal,

    ">":           TK_gr_than,
    "<":           TK_le_than,
    ">=":          TK_gr_equal,
    "<=":          TK_le_equal,
    "&&":          TK_and,
    "~~":          TK_or,
}
other_tk_types = {
    "newline":     TK_newline,

    "str_val":     TK_str_val,
    "char_val":    TK_char_val,
    "int_val":     TK_int_val,
    "float_val":   TK_float_val,

    "EOF":         TK_EOF,

    "identifier":  TK_identifier,
    "unknown":     TK_unknown,
}