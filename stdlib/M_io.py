from core import vartypes
from .    import M_string

def G_puts(arguements:list):
    string:str = arguements[0]
    print(string, end='', flush=True)
    return len(string)

def G_print(arguements:list):
    string:str = arguements[0]
    args       = arguements[1]
    newstr = M_string.G_formatstr(arguements)
    print(newstr, end='', flush=True)
    return newstr

def G_println(arguements:list):
    string:str = arguements[0]
    args       = arguements[1]
    newstr = M_string.G_formatstr(arguements)
    print(newstr, flush=True)
    return newstr

def G_inputstr():
    return input()

def G_inputchar():
    try:
        return input()[0]
    except Exception as e:
        return '\0' # nil

# Structure : name: <type> <value>
variables = {
    # Empty...
}
functions = {
    #"print":   [vartypes.int, ,   [["", vartypes.string], ["*", vartypes.void]]],
    #"println": [vartypes.int, G_println, [["formatting_str", vartypes.string], ["*", None]]],
    
    "puts": {
        "returntype": vartypes.int,
        "func": G_puts,
        "args": [
            {"name": "string",  "datatype": vartypes.string},
        ]
    },
    "print": {
        "returntype": vartypes.int,
        "func": G_print,
        "args": [
            {"name": "format_string",  "datatype": vartypes.string},
            {"name": "*",              "datatype": None}
        ]
    },
    "println": {
        "returntype": vartypes.int,
        "func": G_println,
        "args": [
            {"name": "format_string",  "datatype": vartypes.string},
            {"name": "*",              "datatype": None}
        ]
    },

    "inputchar": {
        "returntype": vartypes.char,
        "func": G_inputchar,
        "args": []
    },
    "inputstr": {
        "returntype": vartypes.string,
        "func": G_inputstr,
        "args": []
    },
}