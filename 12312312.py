def boas_vindas():
    print('+' + '-'*45 + '+')
    print('| Bem vindo ao sistema de cadastros comerciais  |')
    print('| Desenvolvido por Igor Aparecido Marque Pires  |')
    print('+' + '-'*45 + '+')

# CONFIGURAÇÃO INICIAL
lista_contatos = []
id_global = 5590756 # Inteiro (sem aspas) para permitir soma

# FUNÇÃO CADASTRAR
def cadastrar_contato(id):
    print('-'*8 ,'----Menu de cadastrar novo usuario >>>', '-'*8 )
    print(f'Id do contato: {id} ')

    nome = input('Insira o nome do usuario: ')
    atividade = input('Insira a atividade/profissao do usuario: ')
    
    # Tratamento de erro para garantir que telefone seja numero
    try:
        telefone = int(input('Insira o telefone do usuario: '))
    except ValueError:
        print('Telefone invalido. Salvando como 0.')
        telefone = 0

    dicionario_contato = {
        'id': id,
        'nome': nome,
        'atividade': atividade,
        'telefone': telefone
    }
    lista_contatos.append(dicionario_contato.copy())
    print('Contato cadastrado com sucesso!')

# FUNÇÃO CONSULTAR
def consultar_contatos():
    print('-'*8 ,'----Menu de consulta de contatos >>>', '-'*8 )
    while True:
        print('\nEscolha uma opcao:')
        print('1- Consultar Todos')
        print('2- Consultar por ID')
        print('3- Consultar por Atividade')
        print('4- Retornar ao menu')
        
        menu_consultar = input('>>> ')
        
        # --- 1. TODOS ---
        if menu_consultar == '1':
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

        # --- 2. POR ID ---
        elif menu_consultar == '2':
            print('-'*8 ,'Consultando por ID','-'*8)
            try:
                id_busca = int(input('Insira o ID do usuario: '))
            except ValueError:
                print('Digite apenas numeros.')
                continue
            
            encontrou = False
            # CORREÇÃO: O loop correto é "for contato in lista..."
            for contato in lista_contatos:
                if contato['id'] == id_busca:
                    print('-'*40)
                    print('ID:', contato['id'])
                    print('Nome:', contato['nome'])
                    print('Atividade:', contato['atividade'])
                    print('Telefone:', contato['telefone'])
                    print('-'*40)
                    encontrou = True
                    break # Para de procurar ao achar
            
            if not encontrou:
                print('Contato nao encontrado.')

        # --- 3. POR ATIVIDADE ---
        elif menu_consultar == '3':
            print('-'*8 ,'Consultando por Atividade','-'*8)
            atividade_busca = input('Insira a Atividade do usuario: ')
            
            encontrou = False
            for contato in lista_contatos:
                if contato['atividade'].lower() == atividade_busca.lower():
                    print('-'*40)
                    print('ID:', contato['id'])
                    print('Nome:', contato['nome'])
                    print('Atividade:', contato['atividade'])
                    print('Telefone:', contato['telefone'])
                    print('-'*40)
                    encontrou = True
            
            if not encontrou:
                print('Nenhum contato com essa atividade')

        # --- 4. SAIR ---
        elif menu_consultar == '4':
            return # Sai da função e volta pro menu principal
        
        else:
            print('Opcao invalida')

# FUNÇÃO REMOVER
def remover_contato():
    print('----Menu de remover contatos >>>')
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
                encontrou = True
                break
        
        if encontrou:
            break # Sai do loop while e volta pro menu
        else:
            print('ID invalido ou inexistente, digite um id valido.')
            # O loop continua pedindo ID até acertar um valido

# MENU PRINCIPAL (MAIN)
if __name__ == '__main__':
    boas_vindas()
    while True:
        print('\n----Menu Principal->>>')
        print('1- Cadastrar Contato')
        print('2- Consultar Contato')
        print('3- Remover Contato')
        print('4- Encerrar')
        
        menu_principal = input('>> ')
        
        if menu_principal == '1':
            cadastrar_contato(id_global)
            id_global += 1
            
        elif menu_principal == '2':
            consultar_contatos()
            
        elif menu_principal == '3':
            remover_contato()
            
        elif menu_principal == '4':
            print('Encerrando!')
            break
            
        else:
            print('Opcao invalida!')