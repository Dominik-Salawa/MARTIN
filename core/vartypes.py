int      = 0
float    = 1
char     = 2
string   = 3
bool     = 4
void     = 5

function = 7
variable = 8
struct   = 9

def datatype_to_str(num): # Fuck you Python for not having switches
    if   (num == int):
        return "int"
    elif (num == float):
        return "float"
    elif (num == char):
        return "char"
    elif (num == string):
        return "string"
    elif (num == bool):
        return "bool"
    elif (num == void):
        return "void"
    
    elif (num == function):
        return "function"
    elif (num == variable):
        return "variable"
    elif (num == struct):
        return "struct"
    
from core import keywords
def tk_to_datatype(num):
    if   (num == keywords.TK_float):
        return float
    elif (num == keywords.TK_int):
        return int
    elif (num == keywords.TK_string):
        return string
    elif (num == keywords.TK_bool):
        return bool
    elif (num == keywords.TK_char):
        return char
    else:
        raise Exception(f"err {num}")
    
def defaultval(num):
    if   (num == string):
        return ""
    elif (num == int):
        return 0
    elif (num == float):
        return 0.0
    elif (num == bool):
        return False
    elif (num == char):
        return ''
    else:
        raise Exception(f"err {num}")