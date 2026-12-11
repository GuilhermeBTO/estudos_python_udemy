# Variáveis são usadas para salvar algo na memória do computador.
# PEP8: inicie variáveis com letras minúsculas, pode usar
# números e underline _.
# O sinal de = é o operador de atribuição. Ele é usado para
# atribuir um valor a um nome (variável).
# Uso: nome_variavel = expressão

nome_completo = 'Guilherme Barreto'
# nesse exemplo temos: nome_completo = indica onde está salvo na memoria, "guilherme barreto" = objeto do tipo texto
soma_dois_mais_dois = 2 + 2
int_um = bool('1') # por coerção transformou em 1 inteiro, logo 1 = True
print(int_um, type(int_um))
print(nome_completo, soma_dois_mais_dois)

nome = "Guilherme"
idade = 17
maior_de_idade =(idade >= 18)
print('Nome:', nome, ',Idade:', idade)
print('É maior?', maior_de_idade)