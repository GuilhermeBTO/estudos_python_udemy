print('Check de inspeção da sua bicicleta elétrica\n'
      '.\n'
      '.\n'
      '.\n'
      '.\n')
while True:
    bateria  = input('A bateria está carregada? "sim" ou "não": ').lower()
    motor = input('O motor está ligando? "sim" ou "não": ').lower()
    barulho = input('Está fazendo ruído? "sim" ou "não": ').lower()

        #2² = 8 proposições
        if bateria == "sim":
            if motor == "sim":
                if barulho == "sim":
                    print('Realize inspeção mecânica antes de continuar usando.')
                else: 
                    print('Sua bicicleta está funcionando normalmente.')
            else: 
                print('Verifique as conexões e o sistema elétrico.')
        else:
                print("Recomendar verificar a carga e o carregador.")
    else:
        print('Resposta Inválida')
    break