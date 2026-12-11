#fatiamento de string
"""
 012345678
 maquiavel
-876543210
 
fatiamento: [i:f:p] [::]  i= inicio, f= fim, p = passo
len = tamanho da estring ou fatiamento
"""
variavel = "maquiavel"
print(variavel[-7:])
print(variavel[-7])
print(variavel[-6:-2])


print(len(variavel[-6:-2]))
print("----------------------")

print(len(variavel))

print("----------------------")
print(variavel[::-1])       # inicio = 0, fim = 0, e passo -1
print(variavel[-1:-9:-2])
