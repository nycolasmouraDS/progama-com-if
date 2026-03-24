#Entrada de dados
temperatura = int(input('Temperatura atual:'))

#Verificação
if temperatura < 0:
    print('Temperatura abaixo de zero! Cuidado com o congelamento.')

elif temperatura < 15:
    print('Frio intenso no laboratório.')

elif temperatura < 25:
    print('Temperatura agradável.')

else:
    print('Temperatura alta! Ligar sistema de refrigeração.')

#Fim

