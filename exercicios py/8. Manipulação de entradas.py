def exercicio_1():

    entrada_str = input("Digite um número: ")
    if entrada_str.isdigit():
        conv_int = int(entrada_str)
        if conv_int%2 == 0:
            print("O número digitado é par!")
        else:
            print("O número digitado ímpar")
    else:
        print("Você não digitou um número inteiro")
def exercicio_2():
    #entrada_str = input("Digite a sua hora local (ex: 11): ")
    entrada_str = "15"
    conv_int = int(entrada_str[0:2:])

    try:
        if conv_int >= 0 and conv_int <= 11:
            print("Bom dia, Seja bem-vindo")
        elif conv_int > 11 and conv_int <= 17:
            print("Boa tarde, Seja bem-vindo")
        elif conv_int > 17 and conv_int <= 23:
            print("Boa noite, Seja bem-vindo")
        else:
            print("hora fora do padrão")

    except ValueError:
        print("Você não digitou um número inteiro")
def exercicio_3():
    entrada = input("Escreva seu primeiro nome: ")
    nome = entrada.strip(",.;0123456789")

    try:
        requisitos = nome != "" and len(nome) > 1 and len(nome) < 31
        if not requisitos:
            raise ValueError("Nome inválido") #força uma exceção quando requisitos é False

        print(f"Seu nome tem: {len(nome)} letras")
        if len(nome) <= 4:
            print("Seu nome é curto")
        elif len(nome) > 4 and len(nome) < 7:
            print("Seu nome é normal")
        else:
            print("Seu nome é grande")

    except ValueError:
        print("Escreva um nome válido")

exercicio_1() #Importante, se não houver a chamada da função o python entende que é uma função e pula todo o bloco