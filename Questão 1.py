#mensagem de boas vindas
def boas_vindas():
    print('+' + '-'*48 + '+')
    print('|' + '-----Bem vindo a empresa Igor Pires Seguros-----' + '|')
    print('|' + '-Desenvolvido por: Igor Aparecido Marque Pires--' + '|')
    print('+' + '-'*48 + '+')

boas_vindas()
valorbase= float(input('informe o Valor base do seguro: '))
idade= int(input('Informe a idade do cliente: '))

valor_mensal= 0.0 #Armazena o valor final do plano

#Aqui eu cumpro a exigencia dos if, elif, else
#Idade de 0 a 18 tem o valor de 100% ou seja, não muda perante o valor base
if 0 <= idade < 19:
    valor_mensal= valorbase*1

elif 19 <= idade <29:
    valor_mensal= valorbase*1.5
#idade de 19 a 28 anos tem acressimo de 50% então podemos garantir que o valor é de 150%

elif 29 <= idade <39:
    valor_mensal= valorbase*2.25
#idade de 29 a 38 anos tem acressimo de 125% então podemos garantir que o valor é de 225%

elif 39 <= idade <49:
    valor_mensal= valorbase*2.4
#idade de 39 a 48 anos tem acressimo de 140% então podemos garantir que o valor é de 240%

elif 49 <= idade <59:
    valor_mensal= valorbase*3.5
#idade de 49 a 58 anos tem acressimo de 250% então podemos garantir que o valor é de 350%

else:
    valor_mensal= valorbase*6
#Aqui assume-se que qualquer valor acima de 59 tera esse custo de 600%

#Aqui temos a saida final
print(f'O valor do plano é R${valor_mensal:.2f}')

