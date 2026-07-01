from antlr4 import*

from ExprLexer import ExprLexer
import sys
input_stream=FileStream(sys.argv[1])

#lexer = ExprLexer(InputStream(input("? ")))

lexer = ExprLexer(input_stream)


tokens = CommonTokenStream(lexer)



tokens.fill()
print(tokens)

for token in tokens.tokens:
    print("texto ",token.text)
    #print("tipo ",token.type)
    print("linea ",token.line)
    print("columna",token.column)
    nombre_token=lexer.symbolicNames[token.type]
    print("Tipo ",nombre_token)

    print("--------------------")

