from core   import vartypes
from core   import keywords
from core   import error
from core   import parser
from core   import lexer

from stdlib import libinfo

from math   import pow

class LOADSTDLIB():
    def __init__(self, stdlibs_to_load:list):
        self.stdlibs:list = stdlibs_to_load

class NEWVAR():
    def __init__(self, name:str, typeof):
        self.name:str  = name
        self.type      = typeof

class CALLFUNC():
    def __init__(self, name:str, args):
        self.name:str  = name
        self.args      = args

class DELVAR():
    def __init__(self, name:str):
        self.name:str  = name

class ASSIGNVAR():
    def __init__(self, name:str, nodes):
        self.name:str  = name
        self.nodes     = nodes

class CONSTVAR():
    def __init__(self, names:list):
        self.names:list = names

class JUMP_IF_FALSE():
    def __init__(self, ast_tree, skip_amount:int):
        self.ast_tree        = ast_tree
        self.skip_amount:int = skip_amount

class JUMP():
    def __init__(self, skip_amount:int):
        self.skip_amount:int = skip_amount

def op_to_str(t):
    if (t == PLUS_OP):
        return '+'
    if (t == MINUS_OP):
        return '-'
    if (t == DIVIDE_OP):
        return '/'
    if (t == TIMES_OP):
        return '*'
    if (t == POW_OP):
        return '^'
    if (t == MODULUS_OP):
        return '%'
    if (t == EQUAL_TO_OP):
        return '=='
    if (t == NOT_EQUAL_TO_OP):
        return '!='
def str_to_op(string:str):
    if (string == '+'):
        return PLUS_OP
    if (string == '-'):
        return MINUS_OP
    if (string == '/'):
        return DIVIDE_OP
    if (string == '*'):
        return TIMES_OP
    if (string == '^'):
        return POW_OP
    if (string == '%'):
        return MODULUS_OP
    if (string == '=='):
        return EQUAL_TO_OP
    if (string == '!='):
        return NOT_EQUAL_TO_OP

class SINGLE_OP():
    def __init__(self, left):
        self.left      = left

class PLUS_OP():
    def __init__(self, left, right):
        self.left      = left
        self.right     = right

class MINUS_OP():
    def __init__(self, left, right):
        self.left      = left
        self.right     = right

class TIMES_OP():
    def __init__(self, left, right):
        self.left      = left
        self.right     = right

class DIVIDE_OP():
    def __init__(self, left, right):
        self.left      = left
        self.right     = right

class MODULUS_OP():
    def __init__(self, left, right):
        self.left      = left
        self.right     = right

class POW_OP():
    def __init__(self, left, right):
        self.left      = left
        self.right     = right

class EQUAL_TO_OP():
    def __init__(self, left, right):
        self.left      = left
        self.right     = right

class NOT_EQUAL_TO_OP():
    def __init__(self, left, right):
        self.left      = left
        self.right     = right

class M_OBJ():
    def __init__(self, code:str):
        self.astnodes = parser.F_parse(code)

class VM():
    symbols_table       = {}
    state               = 0
    obj:M_OBJ           = None

    def __init__(self, obj:M_OBJ, code:str=None):
        self.code           = code
        self.obj            = obj

    def error(self, message:str, codeexit:int):
        print("ERROR! "+message)
        self.state = codeexit

    def importlib(self, lib):
        info = {}
        for _,name in enumerate(lib.functions):
            info = lib.functions[name]
            self.addfunc(name, info["returntype"], info["func"], info["args"], True)

        for _,name in enumerate(lib.variables):
            info = lib.variables[name]
            self.addvar(name, info["datatype"])
            self.assignvar(name, info["value"])
            if (info["const"]): self.constvar(name)

    def printglobalvalues(self):
        for _,name in enumerate(self.symbols_table):
            v = self.symbols_table[name]
            print(f"Name: {name}")

            for _,name_j in enumerate(v):
                if (name_j in ["datatype", "type"]):
                    print(f" | {name_j}: {vartypes.datatype_to_str(v[name_j])}")
                else:
                    print(f" | {name_j}: {v[name_j]}")

    def addvar(self, name:str, vardatatype:int):
        if (name in self.symbols_table): 
            error.throw_error(f"Identifier {name} <type: {vartypes.datatype_to_str(self.symbols_table[name]["type"])}> has already been declared!")
        self.symbols_table[name] = {"type": vartypes.variable, "datatype": vardatatype, "const": False, "value": None}

    def delvar(self, name:str):
        if (not name in self.symbols_table):
            error.throw_error(f"Identifier {name} doesn't exist (delvar err)!")
        del self.symbols_table[name]

    def typename(self, name:str):
        if (not name in self.symbols_table): 
            error.throw_error(f"Identifier {name} doesn't exist!")
        return self.symbols_table[name]["datatype"]

    def assignvar(self, name:str, value):
        if   (not name in self.symbols_table): 
            error.throw_error(f"Identifier {name} doesn't exist!")
        elif (self.symbols_table[name]["type"] != vartypes.variable):
            error.throw_error(f"Identifier {name} is a function, you can't assign a value to that!")

        if   (type(value) in [float, int]):
            if (self.symbols_table[name]["datatype"] == vartypes.int):
                value = int(value)
            if (self.symbols_table[name]["datatype"] == vartypes.float):
                value = float(value)

        if (type(vartypes.defaultval(self.typename(name))) != type(value) and value != None):
            error.throw_error(f"Attempted to assign <{value}> to \"{name}\" which is a <{vartypes.datatype_to_str(self.typename(name))}>!")

        self.symbols_table[name]["value"] = value

    def getvarval(self, name):
        return self.symbols_table[name]["value"]

    def constvar(self, name:str):
        if   (not name in self.symbols_table): 
            error.throw_error(f"Identifier {name} doesn't exist!")
        elif (self.symbols_table[name]["type"] != vartypes.variable):
            error.throw_error(f"Identifier {name} is a function, you cannot const that!")
        self.symbols_table[name]["const"] = True

    def addfunc(self, name:str, funcreturntype:int, code, args:list, iscorefunc:bool=False):
        if (name in self.symbols_table): 
            error.throw_error(f"Identifier {name} <type: {vartypes.datatype_to_str(self.symbols_table[name]["type"])}> has already been declared!")
        self.symbols_table[name] = {"type": vartypes.function, "datatype": funcreturntype, "code": code, "args": args, "iscorefunc": iscorefunc}

    def evalasttree(self, tree):
        #parser.print_AST_OP_TREE(tree)
        def search(self, node):
            val = None
            t   = type(node)
            c   = op_to_str(t)
            if (t != lexer.LexNode):
                val = search(self, node.left)
                left_type  = type(val) # Already done, we do not need to check if its an identifier and what-not

                right_val  = None
                if (node.right.token == keywords.TK_identifier):
                    if (not node.right.value in self.symbols_table):
                        error.throw_error(f"Identifier \"{node.right.value}\" doesn't exist!")
                    right_val = self.getvarval(node.right.value)
                elif (node.right.token == keywords.TK_true):
                    right_val = True
                elif (node.right.token == keywords.TK_false):
                    right_val = False
                else:
                    right_val = node.right.value
                right_type = type(right_val)

                #print(val, right_val, c)

                if   (t in [EQUAL_TO_OP, NOT_EQUAL_TO_OP]):
                    if (val == None):
                        val = False

                    if (t == EQUAL_TO_OP):
                        val = (val == right_val)
                    else:
                        val = (val != right_val)
                elif (c in ['+', '-', '/', '*', '^', '%']):
                    if (left_type == str and c == '+'): # so string is accepted
                        if (val == None or right_type == None):
                            error.throw_error("Cannot add a <nil> value to a string!")
                    elif (not right_type in [int,float]):
                        error.throw_error(f"Identifier \"{node.right.value}\" must be an int/float for the operation <{c}>!")
                    else:
                        if (val == None or right_type == None):
                            error.throw_error("Cannot add a <nil> value to an int!")

                    if (left_type != right_type and not (left_type in [int,float] and right_type in [int,float])):
                        error.throw_error(f"Cannot use operation <{c}> on a <{left_type}> with a <{right_type}>!")
                    if   (c == '+'):
                        val += right_val
                    elif (c == '-'):
                        val -= right_val
                    elif (c == '/'):
                        if (val == 0 or right_val == 0):
                            error.throw_error("Cannot divide by 0!")
                        val /= right_val
                    elif (c == '*'):
                        val *= right_val
                    elif (c == '^'):
                        val = val ** right_val
                    elif (c == '%'):
                        val %= right_val
            else:
                #print(keywords.tk_to_string(node.token), end=" ")
                if (node.token == keywords.TK_identifier):
                    if (not node.value in self.symbols_table):
                        error.throw_error(f"Identifier \"{node.value}\" doesn't exist!")
                    val = self.getvarval(node.value)
                elif (node.token == keywords.TK_true):
                    val = True
                elif (node.token == keywords.TK_false):
                    val = False
                else:
                    val = node.value

            return val
        
        ##################################

        val = None

        t = type(tree)
        if   (t == SINGLE_OP):
            if (tree.left.token == keywords.TK_identifier):
                name = tree.left.value
                if (not name in self.symbols_table):
                    error.throw_error(f"Identifier \"{name}\" doesn't exist!")
                val = self.symbols_table[name]["value"]
            elif (tree.left.token == keywords.TK_true):
                val = True
            elif (tree.left.token == keywords.TK_false):
                val = False
            else:
                if (tree.left.value == None and tree.left.token != keywords.TK_nil):
                    error.throw_error(f"Trying to assign a token with no value to var <{keywords.tk_to_string(tree.left.token)}>!")

                val = tree.left.value
        else:
            val = search(self, tree)

        return val
    
    #######################################################
            
            

    def run(self, reset_symbols_table:bool=True, DEBUG:bool=False):
        self.state = 0

        if (DEBUG):
            for node in self.obj.astnodes:
                print(type(node))

        if (reset_symbols_table):
            self.symbols_table = {}

        i = 0
        while (i < len(self.obj.astnodes)):
            node = self.obj.astnodes[i]
            t = type(node)

            if (DEBUG):
                print(t, i)

            if   (t == NEWVAR):
                self.addvar(node.name, node.type)

            elif (t == DELVAR):
                if (DEBUG):
                    print("Deleted \"" + node.name + "\"")
                self.delvar(node.name)

            elif (t == ASSIGNVAR):
                if (DEBUG):
                    print("assinging '" + node.name + "' value:", self.evalasttree(node.nodes))
                self.assignvar(node.name, self.evalasttree(node.nodes))

            elif (t == JUMP_IF_FALSE):
                final = self.evalasttree(node.ast_tree)
                if (DEBUG):
                    print("Evaluating ",end='')
                    parser.print_AST_OP_TREE(node.ast_tree)
                    print("Final:",final)
                if (final in [None, False]):
                    i += node.skip_amount
                    if (DEBUG):
                        print(i, node.skip_amount)
                    continue

            elif (t == JUMP):
                i += node.skip_amount
                if (DEBUG):
                    print(i, node.skip_amount)
                continue

            elif (t == LOADSTDLIB):
                #print(f"loadstdlib {node.stdlibs}")
                for lib in node.stdlibs:
                    if (not lib in libinfo.lib):
                        error.throw_error(f"Lib \"{lib}\" doesn't exist as an stdlib!")
                    self.importlib(libinfo.lib[lib])
            
            elif (t == CONSTVAR):
                for name in node.names:
                    self.constvar(name)

            elif (t == CALLFUNC):
                if (not node.name in self.symbols_table):
                    error.throw_error("Doesnt exist")

                if (self.symbols_table[node.name]["iscorefunc"]):
                    args = []

                    j = 0
                    doing_all = False
                    for arg in node.args:
                        if (doing_all):
                            args[-1].append(self.evalasttree(arg))
                        elif (len(self.symbols_table[node.name]["args"]) > j):
                            if (self.symbols_table[node.name]["args"][j]["name"] != "*"):
                                args.append(self.evalasttree(arg))
                            else:
                                doing_all = True
                                if (arg != []): args.append([self.evalasttree(arg)])
                                else:           args.append([])
                        else:
                            doing_all = True
                            args.append([self.evalasttree(arg)])
                        j+=1

                    if (DEBUG):
                        print(f"Args for {node.name}:",args)
                    self.symbols_table[node.name]["code"](args)

            if (DEBUG):
                print("done")
            i+=1

        return self.state