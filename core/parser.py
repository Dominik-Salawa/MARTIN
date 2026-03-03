from core   import lexer
from core   import keywords
from core   import error
from core   import vartypes
from core   import ast
from stdlib import libinfo

'''
t:list = lexer.F_lex("import math;\nimport io;\nprintln(\"Hello!\");\nint xxx = 15; #| Hi\nstring i = \"yo\";\nif (i != \"yo\\0\") {\n\tprint(\"i == %v\", i);\n}\n")

for token in t:
    if (token.value != None):
        print(f"({keywords.tk_to_string(token.token)} \"{token.value}\")", end=" ")
    elif (token.token == keywords.TK_newline):
        print("\\n")
    elif (token.token == keywords.TK_EOF):
        print("EOF")
    else:
        print(keywords.tk_to_string(token.token), end=" ")
'''

def operations_to_tk(node):
    #ast.POW_OP:            keywords.TK_pow,
    #ast.PLUS_OP:           keywords.TK_plus,
    #ast.DIVIDE_OP:         keywords.TK_divide,
    #ast.TIMES_OP:          keywords.TK_times,
    #ast.MINUS_OP:          keywords.TK_minus,
    #ast.MODULUS_OP:        keywords.TK_modulus,

    t = type(node)
    
    if (t == ast.POW_OP):
        return keywords.TK_pow
    if (t == ast.PLUS_OP):
        return keywords.TK_plus
    if (t == ast.DIVIDE_OP):
        return keywords.TK_divide
    if (t == ast.TIMES_OP):
        return keywords.TK_times
    if (t == ast.MINUS_OP):
        return keywords.TK_minus
    if (t == ast.MODULUS_OP):
        return keywords.TK_modulus
    if (t == ast.EQUAL_TO_OP):
        return keywords.TK_equal_to
    if (t == ast.NOT_EQUAL_TO_OP):
        return keywords.TK_not_equal

def print_AST_OP_TREE(tree):
    def search(node):
        if (type(node) != lexer.LexNode):
            search(node.left)
            
            if (type(node) != ast.SINGLE_OP):
                print(keywords.tk_to_string(operations_to_tk(node)), node.right.value, end=' ')
        else:
            #print(keywords.tk_to_string(node.token), end=" ")
            print(f"{node.value}", end=' ')
    
    print("AST Tree: ", end='\0')
    search(tree)
    print()

def F_parse(code:str, DEBUG:bool=False):
    astnodes = []
    tokens:list = lexer.F_lex(code)

    #for token in tokens:
    #    print(keywords.tk_to_string(token.token),end=' ')

    symbol_table = {

    }

    specialdeclaration = [
        keywords.TK_plus_assign,
        keywords.TK_minus_assign,
        keywords.TK_divide_assign,
        keywords.TK_times_assign,
        keywords.TK_pow_assign,
        keywords.TK_modulus_assign,
    ]
    declaration = [
        keywords.TK_string,
        keywords.TK_char,
        keywords.TK_bool,
        keywords.TK_int,
        keywords.TK_float,
    ]
    operations = {
        keywords.TK_pow:        ast.POW_OP,
        keywords.TK_plus:       ast.PLUS_OP,
        keywords.TK_divide:     ast.DIVIDE_OP,
        keywords.TK_times:      ast.TIMES_OP,
        keywords.TK_minus:      ast.MINUS_OP,
        keywords.TK_modulus:    ast.MODULUS_OP,

        keywords.TK_equal_to:   ast.EQUAL_TO_OP,
        keywords.TK_not_equal:  ast.NOT_EQUAL_TO_OP,
    }

    def parse_seg(tokens:list): # if true: only returns remaining tokens to parse | if false: returns an array with tokens, and finished cmds
        if (len(tokens) == 0): return

        temp_astnodes = []

        nonlocal symbol_table
        nonlocal astnodes
    
        index:int = 0
        token:lexer.LexNode = tokens[index]

        def advance():
            nonlocal index
            nonlocal token
            index+=1
            token = tokens[index]
        def peek_forward():
            nonlocal index
            nonlocal token
            return tokens[index+1]
        def advance_skip_newline():
            nonlocal index
            nonlocal token
            index+=1
            token = tokens[index]
            while (token.token == keywords.TK_newline):
                index+=1
                token = tokens[index]
        def mk_op_tree(tokens:list, name:str=""): # FINISH
            nonlocal symbol_table
            
            #for i in tokens:
            #    print(keywords.tk_to_string(i.token), end=" ")

            doing_op:bool = False
            left    = None
            right   = None
            op:int  = None

            token:lexer.LexNode = None
            i = 0
            while (i < len(tokens)):
                token = tokens[i]

                if (doing_op):
                    if (not token.token in operations):
                        error.throw_error(f"Expected an \"operator\", encountered \"{keywords.tk_to_string(token.token)}\"!")
                    op = token.token

                else:
                    if (token.token == keywords.TK_identifier):
                        if (not token.value in symbol_table):
                            if (token.value == name):
                                error.throw_error(f"You cannot reference the same identifier you're declaring <{name}>!")
                            else:
                                error.throw_error(f"Identifier \"{token.value}\" doesn't exist!")

                    if (token.value == None and not token.token in [keywords.TK_true,keywords.TK_false]):
                        error.throw_error(f"Expected a token with value, but gotten a token with no value instead <{keywords.tk_to_string(token.token)}>!")

                    if (left == None):
                        left  = token
                    else:
                        right = token

                if (right):
                    #if (type(left) == lexer.LexNode):
                    #    print(left.value, keywords.tk_to_string(op), right.value)
                    #else:
                    #    print(left.right.value, keywords.tk_to_string(op), right.value)

                    left  = operations[op](left, right)
                    right = None

                doing_op = not doing_op
                i+=1

            if   (not doing_op):
                error.throw_error(f"Expected an \"identifier\" or a value, encountered <END OF OPERATIONS>!")
            elif (left and not right and i == 1):
                left = ast.SINGLE_OP(left)

            return left
        


        ###############################################



        if   (token.token == keywords.TK_newline):
            pass # Finish later

        elif (token.token == keywords.TK_EOL):
            pass # Finish later

        elif (token.token in declaration):
            type_of_datatype:int = vartypes.tk_to_datatype(token.token)

            advance()
            if (token.token != keywords.TK_identifier):
                error.throw_error(f"Expected \"identifier\", gotten \"{keywords.tk_to_string(token.token)}\"!")
            name = token.value

            if (name in symbol_table):
                error.throw_error(f"Identifier \"{token.value}\" is already taken!")

            temp_astnodes.append(ast.NEWVAR(name, type_of_datatype))

            advance()
            ast_tree = ast.SINGLE_OP(lexer.LexNode(keywords.TK_nil)) # nil
            if (token.token == keywords.TK_assign):
                advance_skip_newline()

                assignment_ops = []
                while (token.token != keywords.TK_EOL):
                    assignment_ops.append(token)
                    advance_skip_newline()
                    if (token.token == keywords.TK_EOF):
                        error.throw_error("Tried to parse line, but got <EOF>!")

                ast_tree = mk_op_tree(assignment_ops, name)

            elif (token.token == keywords.TK_EOL):
                ast_tree = ast_tree # Just nil
            else:
                error.throw_error(f"Expected \"=\" or \";\", gotten \"{keywords.tk_to_string(token.token)}\"!")

            symbol_table[name] = {"type": vartypes.variable, "datatype": type_of_datatype, "const": False}
            temp_astnodes.append(ast.ASSIGNVAR(name, ast_tree))
            #print_AST_OP_TREE(ast_tree)

        elif (token.token == keywords.TK_identifier):
            name = token.value

            if (not name in symbol_table):
                error.throw_error(f"Identifier \"{name}\" does not exist!")

            advance()

            if (symbol_table[name]["type"] == vartypes.variable):
                if (symbol_table[name]["const"]):
                    error.throw_error(f"Identifier \"{name}\" is a constant value!")

                if (not (token.token == keywords.TK_assign or token.token in specialdeclaration)):
                    error.throw_error(f"Expected \"=\", gotten \"{keywords.tk_to_string(token.token)}\"!")
                
                tk = token

                ast_tree = ast.SINGLE_OP(lexer.LexNode(keywords.TK_nil)) # nil
                advance()
                    
                assignment_ops = []
                if (tk.token in specialdeclaration):
                    assignment_ops = [lexer.LexNode(keywords.TK_identifier, name), lexer.LexNode(keywords.string_to_tk(keywords.tk_to_string(tk.token)[0]))]

                while (token.token != keywords.TK_EOL):
                    assignment_ops.append(token)
                    advance()
                    if (token.token == keywords.TK_EOF):
                        error.throw_error("Tried to parse line for AST Tree, but got <EOF>!")

                ast_tree = mk_op_tree(assignment_ops, name)
                temp_astnodes.append(ast.ASSIGNVAR(name, ast_tree))
            else: # function
                if (token.token != keywords.TK_parenthesis_l):
                    error.throw_error("Expected '(' but got " + keywords.tk_to_string(token.token) + "!")

                advance()

                nested = 0
                param_tokens = []
                while (True):
                    if (token.token == keywords.TK_parenthesis_r and nested == 0):
                        #for i in param_tokens: print(keywords.tk_to_string(i.token))
                        #print("break", keywords.tk_to_string(token.token))
                        break

                    if   (token.token == keywords.TK_parenthesis_l): nested+=1
                    elif (token.token == keywords.TK_parenthesis_r): nested-=1

                    param_tokens.append(token)
                    advance()
                    if (token.token == keywords.TK_EOF or token.token == keywords.TK_EOL):
                        error.throw_error("Expected finished paramters, got <EOF/L>!")
                
                i = 0
                params = []
                ast_nodes = []
                done_comma = False
                while (i < len(param_tokens)):
                    if (param_tokens[i].token != keywords.TK_comma):
                        ast_nodes.append(param_tokens[i])
                        done_comma = False
                    else:
                        params.append(mk_op_tree(ast_nodes))
                        ast_nodes.clear()
                        done_comma = True
                    i+=1

                if (done_comma):
                    error.throw_error("Trailing comma!")

                if (len(ast_nodes) > 0):
                    params.append(mk_op_tree(ast_nodes))

                # NOTE: For handling * without extra params are handled below :)


                if (len(params) < len(symbol_table[name]["args"])):
                    if (symbol_table[name]["args"][-1]["name"] == "*"):
                        if (len(params) < len(symbol_table[name]["args"])-1):
                            error.throw_error(f"Expected {len(symbol_table[name]["args"])} arguements, gotten {len(params)}.")
                        else:
                            params.append([])
                    else:
                        error.throw_error(f"Expected {len(symbol_table[name]["args"])} arguements, gotten {len(params)}.")

                advance()

                if (token.token != keywords.TK_EOL):
                    error.throw_error(f"Expected <EOL> <;>, gotten {keywords.tk_to_string(token.token)}.")

                temp_astnodes.append(ast.CALLFUNC(name, params))

    #####################################################################################

        elif (token.token in [keywords.TK_if, keywords.TK_while]):
            main = token.token
            advance()

            if (token.token != keywords.TK_parenthesis_l):
                error.throw_error(f"Expected a bracket, got <{keywords.tk_to_string(token.token)}> <if>!")

            advance()

            nested = 0
            ast_tree = []
            while (not (token.token == keywords.TK_parenthesis_r and nested == 0)):
                if   (token.token == keywords.TK_parenthesis_l): nested+=1
                elif (token.token == keywords.TK_parenthesis_r): nested-=1

                ast_tree.append(token)
                advance()
                if (token.token == keywords.TK_EOF):
                    error.throw_error("Expected a finished statement in if, got <EOF>!")
                
            if (len(ast_tree) == 0):
                error.throw_error("No statement in if statement!")

            advance()

            if (not token.token == keywords.TK_brace_l):
                error.throw_error("No scope to process!")

            advance()

            scope_tokens = []
            while (not (token.token == keywords.TK_brace_r and nested == 0)):
                if   (token.token == keywords.TK_brace_l): nested+=1
                elif (token.token == keywords.TK_brace_r): nested-=1

                scope_tokens.append(token)
                advance()
                if (token.token == keywords.TK_EOF):
                    error.throw_error("Expected a finished scope, got <EOF>!")

            scope_tokens.append(lexer.LexNode(keywords.TK_EOF))

            temp_astnodes2 = []
            code = parse_seg(scope_tokens)
            while (code[0]):
                for node in code[1]:
                    temp_astnodes2.append(node)
                code = parse_seg(code[0])

            # calc responsibilites
            skip:int = 0
            responsibilities = [] # names

            for node in temp_astnodes2:
                if (skip != 0):
                    skip -= 1
                    continue

                if   (type(node) == ast.JUMP_IF_FALSE):
                    skip = node.skip_amount
                elif (type(node) == ast.NEWVAR):
                    responsibilities.append(ast.DELVAR(node.name))
                    del symbol_table[node.name]

            # so it can skip past the jump if it exists
            if (main == keywords.TK_if):
                temp_astnodes.append(ast.JUMP_IF_FALSE(mk_op_tree(ast_tree), len(temp_astnodes2)+1+len(responsibilities)))
            else: # while
                temp_astnodes.append(ast.JUMP_IF_FALSE(mk_op_tree(ast_tree), len(temp_astnodes2)+2+len(responsibilities)))

            for node in temp_astnodes2:
                temp_astnodes.append(node)

            for name in responsibilities:
                temp_astnodes.append(name)

            if (main == keywords.TK_while):
                temp_astnodes.append(ast.JUMP(-len(temp_astnodes)))

            del temp_astnodes2

    #####################################################################################

        elif (token.token == keywords.TK_import):  # (token.token in [keywords.TK_import''', keywords.TK_const''']):
            main = token
            advance()

            names:list          = []
            chance_to_exit:bool = False

            while (True):
                if (not chance_to_exit):
                    if (token.token != keywords.TK_identifier):
                        error.throw_error(f"Expected an \"Identifier\", got {keywords.tk_to_string(token.token)} <import>!")

                    if   (not token.value in libinfo.lib and main.token == keywords.TK_import):
                        error.throw_error(f"Expected an Identifier named after one of the stdlibs, got \"{token.value}\" <import>!")
                    elif (not token.value in symbol_table and main.token == keywords.TK_const):
                        error.throw_error(f"Identifier \"{token.value}\" does not exist!")

                    names.append(token.value)
                else:
                    if   (token.token == keywords.TK_EOL):
                        break

                    elif (token.token != keywords.TK_comma):
                        if (token.value):
                            error.throw_error(f"Expected a \",\" or \";\", got \"{token.value}\" ({keywords.tk_to_string(token.token)}) <import>!")
                        else:
                            error.throw_error(f"Expected a \",\" or \";\", got \"{keywords.tk_to_string(token.token)}\" <import>!")
                        
                advance()
                chance_to_exit = not chance_to_exit
                
            if (main.token == keywords.TK_import):
                temp_astnodes.append(ast.LOADSTDLIB(names))

                for lib in names:
                    l = libinfo.lib[lib]

                    for _,var in enumerate(l.variables):
                        if (var in symbol_table):
                            error.throw_error(f"Identifier \"{var}\" already exists!")
                        symbol_table[var] = {"type": vartypes.variable, "datatype": l.variables[var]["datatype"], "const": l.variables[var]["const"]}
                    for _,func in enumerate(l.functions):
                        if (func in symbol_table):
                            error.throw_error(f"Identifier \"{func}\" already exists!")
                        symbol_table[func] = {"type": vartypes.function, "datatype": l.functions[func]["returntype"], "args": l.functions[func]["args"], "code": l.functions[func]["func"], "iscorefunc": True}
            else:
                temp_astnodes.append(ast.CONSTVAR(names))
                for name in names: symbol_table[name]["const"] = True

        else:
            if   (token.token == keywords.TK_EOF):
                return [None, temp_astnodes]
            elif (not token.value):
                error.throw_error(f"Unknown next step for {keywords.tk_to_string(token.token)}, expected <identifier>!")
            else:
                error.throw_error(f"Unknown next step for {keywords.tk_to_string(token.token)} <{token.value}>, expected <identifier>!")

        advance()
        #print(keywords.tk_to_string(token.token), token.value)
        if (token.token != keywords.TK_EOF):
            return [tokens[index:], temp_astnodes]
        else:
            return [None, temp_astnodes]
    ####################################################################################

    # Keep running
    x = parse_seg(tokens)
    for node in x[1]:
        astnodes.append(node)

    while (x[0]):
        x = parse_seg(x[0])
        for node in x[1]:
            astnodes.append(node)

    if (DEBUG):
        print("parser is done, pursuing execution")

    return astnodes