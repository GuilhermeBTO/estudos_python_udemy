from datetime import datetime

peso = 65.586
altura = 1.68
Calculo_IMC = peso / altura**2
nome = 'Guilherme Barreto'

#Introdução a f-strings
linha_1 = f'{nome} seu peso é {peso:.2f}kg e a sua altura é {altura:.2f}m.'
linha_2 = f'Logo, seu IMC é {Calculo_IMC:.2f}.'
print(linha_1)
print(linha_2)

print() # para pular uma linha

frutas = ['banana', 'maçã','pera', 'uva','abacate', 'tomate'] #lista é um objeto do tipo texto
for fruta in frutas:
    #para adicionar espaços usa-se {variavel:n} n=total de espaços
    minha_fruta = f"Nome: {fruta:12} - Número de letras: {len(fruta):3}"
    print(minha_fruta)

print()

data = datetime.now()

minha_data = f'A data de hoje é: {data}'
minha_data_abreviada = f'A data de hoje é: {data:%d/%m/%y}'
print(minha_data)
print(minha_data_abreviada)
