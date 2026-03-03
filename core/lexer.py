from core import keywords
from core import vartypes
from core import error

debug_mode = False

class LexNode():
    def __init__(self, TK:int, value=None):
        self.token = TK
        self.value = value

def string_to_lexnode(string_TK:str, strict_flush_into:int=None):
    node:LexNode = LexNode(keywords.TK_unknown, None)

    if (not strict_flush_into):
        if (string_TK in keywords.keywords):
            node.token = keywords.keywords[string_TK]

        elif (string_TK in keywords.operations):
            node.token = keywords.operations[string_TK]

        elif (string_TK in keywords.symbols):
            node.token = keywords.symbols[string_TK]

        elif (string_TK in keywords.other_tk_types):
            node.token = keywords.other_tk_types[string_TK]

        elif (keywords.is_valid_identifier(string_TK)):
            node.token = keywords.TK_identifier
            node.value = string_TK

        elif (keywords.is_valid_int_val(string_TK)):
            node.token = keywords.TK_int_val
            node.value = int(string_TK)

        elif (keywords.is_valid_flt_val(string_TK)):
            node.token = keywords.TK_float_val
            node.value = float(string_TK)

        else:
            node.value = string_TK
    else:
        if (strict_flush_into == keywords.TK_str_val and string_TK in [None, ""]):
            string_TK = ""

        node.token = strict_flush_into
        node.value = string_TK

    return node

def F_lex(code:str):
    token_list:list  = []
    token_buffer:str = ""
    
    def flush(from_where:str, specific_token:int=None):
        nonlocal token_buffer

        if (token_buffer == "" and not specific_token == keywords.TK_str_val):
            return

        nonlocal token_list

        if (debug_mode):
            print(f"got {token_buffer} from {from_where}")

        token_list.append(string_to_lexnode(token_buffer, specific_token))
        token_buffer = ""

    code += '\0'

    m_comment_depth  = 0
    doing_comment    = False

    skip = 0

    specialchars = "#[]{}()?:;,."
    operators = "!+-/*%^="

    valid_escapes = {
        'n':  '\n', 
        'r':  '\r', 
        't':  '\t', 
        'b':  '\b', 
        'a':  '\a', 
        'v':  '\v', 
        '\\': '\\',
        '\"': '\"',
        '\'': '\'',
    }
    
    from string import ascii_letters, digits, punctuation
    include = ascii_letters + digits + punctuation + ' '

    i = -1
    while (i < len(code)):
        i+=1
        char = code[i]

        if (char == '\0'):
            if (debug_mode):
                print("\\0")
            flush("\\0")
            token_buffer = None
            flush("\\0", keywords.TK_EOF)
            break
        
        if   (char == '\n'):
            if (debug_mode):
                print("\\n")

            doing_comment = False
            
            flush("\\n")
            token_buffer += '\n'
            flush("\\n", keywords.TK_newline)
        
        elif (skip > 0):
            skip -= 1
            continue

        elif (doing_comment):
            continue

        elif (char in specialchars):
            flush("special char")

            if (char == '#'):
                if (code[i+1] == '|'):
                    if (debug_mode):
                        print("doing comment")
                    i+=2
                    char = code[i]
                    while (char != '\n' and char != '\0'):
                        #print(char)
                        i+=1
                        char = code[i]
                    i-=1
                else: #\ Yo \#
                    token_buffer += char
                    flush("special char")

            else:
                token_buffer = char
                flush("special char")

        elif (char == '\"'):
            flush("string")
            j = i+1

            while (j < len(code)-1):
                jchar = code[j]

                if (jchar == '\"'):
                    flush("string", keywords.TK_str_val)
                    break
                elif (jchar == '\n' or jchar == '\0'):
                    error.throw_error("String unexpectedly ends!")
                elif (jchar == '\\'):
                    j += 1
                    jchar = code[j]

                    if (jchar in keywords.digits):
                        octal_vals = jchar

                        for _ in range(2):
                            j+=1
                            jchar = code[j]

                            if (jchar in keywords.digits):
                                octal_vals += jchar
                            else:
                                j-=1
                                break

                        l = len(octal_vals)-1
                        
                        value = 0
                        for digit in octal_vals:
                            num = int(digit)

                            if (not num in range(8)): # 7
                                error.throw_error(f"Invalid octal code (\\{octal_vals}). Each octal digit must be between 0-7!")

                            value += num * pow(8, l)
                            l-=1

                        if (value > 255):
                            error.throw_error(f"Invalid octal code (\\{octal_vals}). The octal code must be value 0-255!")

                        token_buffer += chr(value)
                    elif (jchar in valid_escapes):
                        token_buffer += valid_escapes[jchar]
                    else:
                        error.throw_error(f"Invalid escape code <\\{jchar}>!")
                else:
                    token_buffer += jchar
                j+=1
            i = j

        elif (char in operators):
            flush("op")
            token_buffer += char
            
            if (code[i+1] == '='):
                token_buffer += code[i+1]
                skip = 1
            flush("op")

        elif (char == ' '):
            flush("space")
        elif (char in include):
            token_buffer += char

    return token_list





'''
class lexstate():
    current_token:LexNode = LexNode(keywords.TK_unknown)
    current_line:int      = 1
    current_column:int    = 1
    on_token:int          = 0
    code:str              = ""
lexstate = lexstate()

def F_reset_lexstate(code:str):
    lexstate.current_line   = 1
    lexstate.current_column = 1
    lexstate.on_token       = 0
    lexstate.current_token  = LexNode(keywords.TK_unknown)
    lexstate.code           = code

def F_lex_next():
    code = lexstate.code
    length_of_code = len(code)
    code += '\0'
    i = 0

    lexstate.on_token += 1
    token_buffer:str   = ""
    token:LexNode      = None
    on_token:int       = 0

    def increment_safely():
        nonlocal i
        nonlocal length_of_code
        i += 1
        return i < length_of_code

    def flush(specific_TK_type:int=None):
        nonlocal token_buffer
        nonlocal token
        
        if (token_buffer == ""): 
            return
            
        on_token += 1

        if (on_token == lexstate.on_token):
            print(f"got {token_buffer}")
            token = string_to_lexnode(token_buffer)

        token_buffer = ""


    char = None
    while (on_token < lexstate.current_token):
        char = code[i]

        if   (char == ' '):
            flush()
        elif ()
        
        i += 1 # No need to increment safely as it checks

    Above is for another time

''' 