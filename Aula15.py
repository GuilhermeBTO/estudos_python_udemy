#Condicionais Simples:
# if // elif // else 
# se // ou se // caso contrário

entrada = input('Bem vindo! escolha "sacar" , "depositar" ou "sair": ').lower() 
#.Lower() = transforma a entrada do usuário em letras minúsculas, para evitar erros de digitação

if entrada == 'sacar':
    print('Voce escolheu sacar')
elif entrada == 'depositar':
    print('Voce escolheu depositar')
elif entrada == 'sair':
    print('Voce escolheu sair')
else:
    print('Opção inválida, tente novamente')
    

#breakpoint = interpretador para a execução do código
#representado pela bolinha vermelha no canto esquerdo do editor

