"""
Tratamento de exceções : erros
try and except:
try - tentar executar o codigo
except - ocorreu um erro ao tentar executar

"""
print(123)
print(565)
#print(int('a')) #vai dar erro de ValueError

#OBS input sempre retornará string

numero = input("vou dobrar o número que você digitar: ")

try:
    numero_int = int(numero)
    print('STR: ', numero)
    print(f"o dobro do {numero_int} é: {numero_int*2}")

except:
    print("isso não é um número")