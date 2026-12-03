#sistema de login
usuarios = [] #Criei um vetor para armazenar alguns dados enquanto roda o appp.ç

while True:
    opção = input('Escolha uma opção:'
              '\n1. Cadastrar'
              '\n2. Entrar'
              '\n3. Sair'
              '\n: ')
    match opção:
        case "1":
            login = input('Cadastre o seu login: ') 
            senha = input('cadastre e a senha: ')
            if login in usuarios:
                print('Usuário já cadastrado')
            else:
                usuarios[login] = senha
                print('Usuário cadastrado com sucesso')

        case "2": 
            
            login = input('Digite seu nome de usuário para entrar: ')
            senha = input('Digite sua senha: ')
            if login in usuarios and usuarios[login] == senha:
                print('Login efetuado com sucesso!')
            else:
                print('Usuário ou senha incorretos!')

        case "3":
            print('fechando programa')
            break
        
        case _:
            print('Opção inválida!')