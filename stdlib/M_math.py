from core import vartypes
import math

def G_ln(arguements:list):
    return math.log(arguements[0])
def G_log(arguements:list):
    base:float     = arguements[0]
    exponent:float = arguements[1]
    return math.log(base, exponent)

def G_pow(arguements:list):
    base:float     = arguements[0]
    power_of:float = arguements[1]
    return math.pow(base, power_of)

# All of these only take one arg (x)
def G_sin(arguements:list):                         return math.sin (arguements[0])
def G_cos(arguements:list):                         return math.cos (arguements[0])
def G_tan(arguements:list):                         return math.tan (arguements[0])

def G_arcsin(arguements:list):                      return math.asin(arguements[0])
def G_arccos(arguements:list):                      return math.acos(arguements[0])
def G_arctan(arguements:list):                      return math.atan(arguements[0])

variables = {
    "pi": {"datatype": vartypes.float, "value": 3.1415926535897, "const": True},
    #"test": {"type": vartypes.float, "value": 492491420190132, "const": True},
}
functions = {
    "ln": {
        "returntype": vartypes.float,
        "func": G_ln,
        "args": [
            {"name": "base",     "datatype": vartypes.float},
        ]
    },
    "log": {
        "returntype": vartypes.float,
        "func": G_log,
        "args": [
            {"name": "base",     "datatype": vartypes.float},
            {"name": "exponent", "datatype": vartypes.float},
        ]
    },
    "pow": {
        "returntype": vartypes.float,
        "func": G_pow,
        "args": [
            {"name": "base",     "datatype": vartypes.float},
            {"name": "exponent", "datatype": vartypes.float},
        ]
    },

    "sin": {
        "returntype": vartypes.float,
        "func": G_sin,
        "args": [
            {"name": "x", "datatype": vartypes.float},
        ]
    },
    "cos": {
        "returntype": vartypes.float,
        "func": G_cos,
        "args": [
            {"name": "x", "datatype": vartypes.float},
        ]
    },
    "tan": {
        "returntype": vartypes.float,
        "func": G_tan,
        "args": [
            {"name": "x", "datatype": vartypes.float},
        ]
    },
    "arcsin": {
        "returntype": vartypes.float,
        "func": G_arcsin,
        "args": [
            {"name": "x", "datatype": vartypes.float},
        ]
    },
    "arccos": {
        "returntype": vartypes.float,
        "func": G_arccos,
        "args": [
            {"name": "x", "datatype": vartypes.float},
        ]
    },
    "arctan": {
        "returntype": vartypes.float,
        "func": G_arctan,
        "args": [
            {"name": "x", "datatype": vartypes.float},
        ]
    },
}