from core import vartypes
import time

def G_sleep(arguements:list):
    miliseconds:int = arguements[0]
    time.sleep(miliseconds / 1000)

variables = {

}
functions = {
    "sleep": {
        "returntype": vartypes.void,
        "func": G_sleep,
        "args": [
            {"name": "miliseconds",  "datatype": vartypes.int},
        ]
    },
}