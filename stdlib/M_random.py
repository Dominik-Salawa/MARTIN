from core import vartypes
import random

def randint(arguements:list):
    minimum:int = arguements[0]
    maximum:int = arguements[1]
    return random.randint(minimum, maximum)

variables = {
    # Empty...
}
functions = {
    "randint": {
        "returntype": vartypes.int,
        "func": randint,
        "args": [
            {"name": "minimum", "datatype": vartypes.int},
            {"name": "maximum", "datatype": vartypes.int}
        ]
    },
}