from core import vartypes
import os
import subprocess

def G_system(arguements:list):
    command:str = arguements[0]
    os.system(command)

variables = {

}
functions = {
    "system": {
        "returntype": vartypes.void,
        "func": G_system,
        "args": [
            {"name": "command",  "datatype": vartypes.string},
        ]
    },
}