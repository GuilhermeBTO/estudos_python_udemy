#Operadores in e not in
#
#iteráveis: strings, listas e dicionários
nome = "guilherme"
lista = [2,"3",4,5]
#print(nome[3])
#print(lista[2])
#print()
# objt in variavel:
#print("3" in lista)
#print("gui" not in nome)

entrada = input("digite seu nome:  ")
encontrar = input("digite o que quer encontra no nome: ")

if encontrar in entrada:    
    print(f"os itens encontrados em {entrada} foram: {encontrar}")
else:
    print(f"nada encontrado em {entrada}")