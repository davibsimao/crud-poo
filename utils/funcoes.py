from sistema.sistema import Cliente
from time import sleep

def menu():
    print('-' * 30)
    print('''O que você deseja fazer?
[ 1 ] Criar cliente
[ 2 ] Listar clientes
[ 3 ] Buscar por email
[ 4 ] Atualizar dados
[ 5 ] Remover cliente
[ 6 ] Sair do programa''')

def cadastrar():
    print('-'*30)
    print(f'{"NOVO CADASTRO".center(30)}')
    nome = input('Nome: ')
    idade = int(input('Idade: '))
    email = input('Email: ').strip().lower()

    ja_existe = False

    from banco.conexao import cursor

    comando = "SELECT * FROM cliente WHERE email = %s"
    cursor.execute(comando, (email,))
    resultado = cursor.fetchone()

    if resultado:
        print('ERRO: Essa pessoa já está cadastrada!')
        sleep(1)
        ja_existe = True

    if not ja_existe:
        
        from banco.conexao import inserir_cliente
        inserir_cliente(nome, idade, email)

        print('Novo cliente adicionado com sucesso!')
        sleep(1)

def mostrar_clientes():
    from banco.conexao import listar_clientes

    clientes = listar_clientes()
    if not clientes:
        print('Lista vazia, Não há clientes para listar.')
    else:
        print('-'*60)
        print(f'{"LISTA DE CLIENTES".center(60)}')
        for cliente in clientes:
            nome, idade, email = cliente
            print(f'Cliente: {nome} | Idade: {idade} | Email: {email}')       
        print('-'*60)

def buscar_email():
    from banco.conexao import buscar_cliente


    print('-'*30)
    print(f'{"BUSCANDO CLIENTE".center(30)}')
    print('-'*30)
    email = input('Email do cliente: ').strip().lower()

    resultado = buscar_cliente(email)

    if resultado:
        nome, idade, email = resultado
        print(f'Cliente encontrado: {nome} | {idade} | {email}')
    else:
        print('Cliente não encontrado!')


def atualizar_dados():
    from banco.conexao import atualizar_cliente, buscar_cliente

    print('-'*50)
    print(f'{"ATUALIZANDO DADOS".center(50)}')
    print('-'*50)

    email_antigo = input('Email do cliente que deseja alterar os dados: ').strip().lower()

    busca = buscar_cliente(email_antigo)

    if busca:
        print('Cliente encontrado!')

        novo_nome = input('NOVO NOME: ')
        nova_idade = int(input('NOVA IDADE: '))
        novo_email = input('NOVO EMAIL: ').strip().lower()

        if novo_email != email_antigo:
            email_existe = buscar_cliente(novo_email)

            if email_existe:
                print('ERRO: Esse email já está em uso!')
                return

        atualizado = atualizar_cliente(novo_nome, nova_idade, novo_email, email_antigo)

        if atualizado:
            print('Cliente atualizado com sucesso!')
        else:
            print('Erro ao atualizar cliente!')

    else:
        print('USUARIO NÃO ENCONTRADO.')


def remover_dados():
    from banco.conexao import buscar_cliente, remover_cliente, listar_clientes

    clientes = listar_clientes()

    if not clientes:
        print('Não há clientes para remover')
        return
    
    email_digitado = input('Email da pessoa que deseja remover: ').strip().lower()

    busca = buscar_cliente(email_digitado)

    if busca:
        nome, idade, email = busca

        removido = remover_cliente(email_digitado)

        if removido:
            print(f'Cliente: {nome}, Idade: {idade}, Email: {email}\nRemovido com sucesso!')
        else:
            print('Erro ao remover cliente!')
    
    else:
        print('Não encontrado na lista de cadastros!')
