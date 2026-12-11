A = 'Guilherme'
B = 65 #peso
C = 1.68 #altura
D = B / C**2 #imc


string = 'a = {va1}, b = {va2}kg, c = {va3:.2f}m, d = {va4:.2f}'
formato = string.format(va1 = A,va2 = B,va3 = C,va4 = D)
print(formato)

#.format() é um método de string que permite formatar strings de maneira flexível.
# va1 = A (Parametros = argumentos nomeados)