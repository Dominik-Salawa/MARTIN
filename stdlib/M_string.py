from core import error
from core import vartypes

def G_formatstr(arguements:list):
    string:str = arguements[0]
    args       = arguements[1]

    newstr   = ""
    doingfmt = False
    argi     = 0

    def do_arr(arr):
        nonlocal newstr
        for i in arr:
            if   (i == None):
                newstr += "nil"
            elif (type(i) == int or type(i) == bool or type(i) == float):
                newstr += str(i).lower()
            elif (type(i) != list and len(i) == 1):
                newstr += str(i)
            else:
                do_arr(i)

    for char in string:
        if   (doingfmt):
            doingfmt = False
            if   (char == 'v'):
                if   (args[argi] == None):
                    newstr += "nil"
                elif (type(args[argi]) == bool):
                    newstr += str(args[argi]).lower()
                elif (type(args[argi]) != list and type(args[argi]) != str):
                    newstr += str(args[argi])
                else:
                    try:
                        do_arr(args[argi])
                        argi += 1
                    except Exception as e:
                        newstr += ""
                argi += 1
            elif (char == '%'):
                newstr += '%'
            else:
                error.throw_error("Formatting symbol is incorrect!")
        elif (char == '%'):
            doingfmt = True
        else:
            newstr += char
    
    if (doingfmt):
        error.throw_error("Formatting symbol not finished!")

    return newstr

variables = {

}
functions = {
    "formatstr": {
        "returntype": vartypes.int,
        "func": G_formatstr,
        "args": [
            {"name": "format_string",  "datatype": vartypes.string},
            {"name": "*",              "datatype": None}
        ]
    },
}