import sys

from core   import lexer
from core   import parser
from core   import ast

from core   import vartypes
from core   import keywords
from core   import error

from stdlib import libinfo

###################################################


# FINISH SO IT ALSO WORKS WITH ==
# parser.F_parse("int idk = 41 + 1 / 2 + 22 + 10;")


###################################################

#importlib(M_math)
#importlib(M_io)
#importlib(M_random)
#importlib(M_string)

#values["print"]["code"]("Whats your name?> ")
#name = values["inputstr"]["code"]()
#values["println"]["code"]("Wsg, \"%v\"", name)

try:
    file_location:str = ""

    try:
        file_location = sys.argv[1]
    except Exception as e:
        file_location = ""

    if (file_location == ""):
        error.throw_error("No file to open!")

    FILE = None

    try:
        FILE = open(file_location, "r")
    except Exception as e:
        error.throw_error(f"Failed to open file \"{file_location}\", \"{e}\"")

    code:str = FILE.read()
    FILE.close()

    #print(code)

    #parser.F_parse(code)

    obj:ast.M_OBJ = ast.M_OBJ(code)

    #obj:ast.M_OBJ = ast.M_OBJ('')

    '''
    obj.astnodes = [
        ast.NEWVAR("x", vartypes.int),
        ast.NEWVAR("y", vartypes.int),
        ast.ASSIGNVAR("x", ast.SINGLE_OP(lexer.LexNode(keywords.TK_int, 1))),
        ast.ASSIGNVAR("y", ast.SINGLE_OP(lexer.LexNode(keywords.TK_int, 0))),

        # While loop
        ast.JUMP_IF_FALSE(ast.NOT_EQUAL_TO_OP(lexer.LexNode(keywords.TK_identifier, "x"), lexer.LexNode(keywords.TK_int_val, 1)),4),
        ast.ASSIGNVAR("x", ast.PLUS_OP(lexer.LexNode(keywords.TK_identifier, "x"), lexer.LexNode(keywords.TK_int, 15))),
        ast.ASSIGNVAR("y", ast.PLUS_OP(lexer.LexNode(keywords.TK_identifier, "x"), lexer.LexNode(keywords.TK_int, 15))),
        ast.JUMP(-3),

        ast.ASSIGNVAR("x", ast.PLUS_OP(lexer.LexNode(keywords.TK_identifier, "x"), lexer.LexNode(keywords.TK_int, 1))),
        ast.ASSIGNVAR("y", ast.PLUS_OP(lexer.LexNode(keywords.TK_identifier, "x"), lexer.LexNode(keywords.TK_int, 15))),
    ]
    '''

    vm:ast.VM = ast.VM(obj)

    code = vm.run(DEBUG=False)
    #vm.printglobalvalues()
    sys.exit(code)
except KeyboardInterrupt:
    print()
    sys.exit(1)

    #printvalues()
    #print(len(values))