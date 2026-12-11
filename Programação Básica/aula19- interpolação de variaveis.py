"""
interpolação de variaveis]
OBS IMPORTANTE = Não pode usar virgula antes do %
Porque % é um operador de formatação: ele precisa ficar 
entre a ["string" % (variavel)] e os valores que vão preencher os marcadores.
d e i para inteiro
f para float
s para string
b para boleano
x e X para hexadecimal (ABCabc1234567890) 
"""

nome = "guilherme"
saldo = 100
print('bem vindo, %s, seu saldo atual é R$%.2f' % (nome, saldo))