"""
No Python, built-in (ou embutido / nativo) refere-se a funções, tipos de dados,
classes e exceções que já vêm prontos no interpretador.
Você pode usá-los em qualquer parte do código sem precisar
instalar nada ou escrever um import.
biblioteca:
https://docs.python.org/pt-br/3/builtins/stdtypes.html

-- Embutidos imutáveis com python: STR, INT, BOOL,FLOAT --
todos eles são objetos

"""
string = "guilherme"
# letra = string[2] # é a letra " i" 
# string[2] = "ABC"

print(string)
# irá dar erro porque é imutável
#no exemplo abaixo criamos outra variavel
outra_variavel = f"{string[:2:]}ABC{string[3::]}"
print(outra_variavel)
# ao digitar uma variavel e colocar um ponto após
#temos uma lista do vscode sobre os metodos do objeto
print(string.zfill(30))