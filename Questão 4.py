#mensagem de boas vindas
def boas_vindas():
    print('+','-'*45,'+')
    print('|','Bem vindo ao sistema de cadastros comerciais',' |')
    print('|','Desenvolvido por Igor Aparecido Marque Pires',' |')
    print('+','-'*45,'+')

#Alguns dados iniciais (lista e variavel de idglobal)
lista_contatos= []
id_global = 5590756

#função de cadastro
def cadastrar_contato(id):
    print('-'*8 ,'----Menu de cadastrar novo usuario >>>', '-'*8 )
    print(f'Id do contato: {id} ')

    nome = input('Insira o nome do usuario: ')
    atividade = input('Insira o atividade/profissão do usuario: ')
    #Isso garante que o telefone seja de fato um numero
    try:
        telefone = int(input('Insira o telefone do usuario: '))
    except ValueError:
         print('Telefone Invalido. Salvando como 0')
         telefone = 0
    #aqui temos um dicionario de contatos e a lista de contatos que esta ligada ao dicionario, então ela busca dados dele
    dicionario_contato = {'id': id,'nome': nome, 'atividade':atividade, 'telefone': telefone}
    lista_contatos.append(dicionario_contato.copy())
    print('Cadastrado com sucesso!')

#função de consulta
def consultar_contatos():
    print('-'*8 ,'----Menu de consulta de contatos >>>', '-'*8 )
    while True:
        print('\nEscolha uma opcao:')
        print('1- Consultar Todos')
        print('2- Consultar por ID')
        print('3- Consultar por Atividade')
        print('4- Retornar ao menu')

        
        menu_consultar = input('>>> ')
        
        if menu_consultar == '1':
            #1 consulta entre todos os contatos
            print('-'*8 ,'consultando todos >>>','-'*8)
            if not lista_contatos:
                print('Nenhum contato cadastrado')

            for contato in lista_contatos:
                print('-'*40)
                print('ID:', contato['id'])
                print('Nome:', contato['nome'])
                print('Atividade:', contato['atividade'])
                print('Telefone:', contato['telefone'])
                print('-'*40)

        elif menu_consultar == '2':
                #o 2 consulta por ID de usuario
                print('-'*8 ,'Consultando por ID','-'*8)
                try:
                    id_busca = int(input('Insira o ID do usuario: '))
                except ValueError:
                    print('Digite apenas números.')
                    continue
                encontrou= False

                for contato in lista_contatos:
                    if contato['id'] == id_busca:
                        print('-'*40)
                        print('ID:', contato['id'])
                        print('Nome:', contato['nome'])
                        print('Atividade:', contato['atividade'])
                        print('Telefone:', contato['telefone'])
                        print('-'*40)
                        encontrou= True
                        break
                    #Caso não encontre o contato, exibe uma mensagem
                if not encontrou:
                    print('Contato não encontrado.')
        elif menu_consultar == '3':
            #Consulta por atividade
            print('-'*8 ,'Consultando por Atividade','-'*8)
            atividade_busca = input('Insira a Atividade do usuario: ')
            encontrou= False
            #esse 'encontrou' que uso nos elifs serve pra eu alternar entre true e false, true se acha o dado e ele mantem false caso não encontre
            for contato in lista_contatos:
                if contato['atividade'].lower() == atividade_busca.lower():
                    print('-'*40)
                    print('ID:', contato['id'])
                    print('Nome:', contato['nome'])
                    print('Atividade:', contato['atividade'])
                    print('Telefone:', contato['telefone'])
                    print('-'*40)
                    encontrou= True
            if not encontrou:
                    print('Nenhum contato com essa atividade')

        elif menu_consultar == '4':
            return
        #retorna ao menu anterior

        else:
            print('Opção inválida')

def remover_contato():
     print('----Menu de remover contatos >>>')
     #remover contatos
     while True:
        try:
            id_del = int(input('Insira o id do usuario que deseja excluir: '))
        except ValueError:
             print('Digite apenas numeros.')
             continue
        encontrou = False

        for contato in lista_contatos:
             if contato['id'] == id_del:
                  lista_contatos.remove(contato)
                  print('Contato removido com sucesso!')
                  encontrou= True
                  break
        if encontrou:
            break
            #sai do loop while e volta pro menu
        else:
            print('ID invalido ou inexistente, digite um id valido')
            #o loop continua até digitar um ID valido

if __name__ == '__main__':
    boas_vindas()
    while True:
        
        #aqui chegamos de fato ao codigo
        print('----Menu Principal->>>')
        menu_principal = input ('Escolha uma opção:\n' +
                                '1- Cadastrar Contato\n' +
                                '2- Consultar Contato\n' +
                                '3- Remover Contato\n' +
                                '4- Encerrar\n' +
                                '>> '
            
        )
                #iniciamos com um input para o usuario selecionar um menu
        if menu_principal == '1':
            cadastrar_contato(id_global)
            #Sempre que cadastra um contato acrescenta 1 ao numero ao id global
            id_global += 1
            pass
        elif menu_principal == '2':
            consultar_contatos()
            #busca o def de consultar contatos
            pass
        elif menu_principal == '3':
            remover_contato()
            #remove contato
            pass
        elif menu_principal == '4':
            print('Encerrando!')
            #encerra o programa
            break
        else:
            print('Opção invalida!')
            #errou o numero! Não existe no menu