nota_1 = float(input('Digite a primeira nota do aluno: ')) 
nota_2 = float(input('Digite a segunda nota do aluno: '))

if 0 <= nota_1 <= 10 and 0 <= nota_2 <= 10:
    media = (nota_1 + nota_2) / 2

    if media >= 7:
        print(f'Nota final: {media:.2f}, Aprovado')
    elif media >= 5:
        print(f'Nota final: {media:.2f}, Recuperação')
    else:
        print(f'Nota final: {media:.2f}, Você está Reprovado!')
else:
    print('Insira as notas no intervalo correto (0 - 10)')