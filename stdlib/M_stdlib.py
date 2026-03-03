from core import error
from core import vartypes

def G_exit(arguements:list):
    exit_code:int = arguements[0]

variables = {

}
functions = {
    "exit": {
        "returntype": vartypes.void,
        "func": G_exit,
        "args": [
            {"name": "exit_code",  "datatype": vartypes.int},
        ]
    },
}