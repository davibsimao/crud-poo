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

def cadastrar(clientes):
    print('-'*30)
    print(f'{"NOVO CADASTRO".center(30)}')
    nome = input('Nome: ')
    idade = int(input('Idade: '))
    email = input('Email: ').strip().lower()

    ja_existe = False
    for cliente in clientes:
        if cliente.email.lower() == email:
            print('ERRO: Essa pessoa já está cadastrada!')
            sleep(1)
            ja_existe = True
            break

    if not ja_existe:
        novo_cliente = Cliente(nome, idade, email)
        clientes.append(novo_cliente)
        print('Novo cliente adicionado com sucesso!')
        sleep(1)

def listar_clientes(clientes):
    if not clientes:
        print('Lista vazia, Não há clientes para listar.')
    else:
        print('-'*60)
        print(f'{"LISTA DE CLIENTES".center(60)}')
        for cliente in clientes:
            print(f'Cliente: {cliente.nome} | Idade: {cliente.idade} | Email: {cliente.email}')
        print('-'*60)

def buscar_email(clientes):
    print('-'*30)
    print(f'{"BUSCANDO CLIENTE".center(30)}')
    print('-'*30)
    email = input('Email do cliente: ').strip().lower()

    encontrado = False

    for cliente in clientes:
        if cliente.email.lower() == email:
            print(f'''Cliente encontrado:
nome: {cliente.nome} | idade: {cliente.idade}''')
            encontrado = True
            break

    if not encontrado:
        print('Cliente não cadastrado!')

def atualizar_dados(clientes):
    print('-'*50)
    print(f'{"ATUALIZANDO DADOS".center(50)}')
    print('-'*50)
    email_alt = input('Email que deseja alterar os dados: ').strip().lower()

    encontrado = False

    for cliente in clientes:
        if cliente.email.lower() == email_alt:
            nome = input('Novo nome: ')
            idade = int(input('Nova idade: '))
            novo_email = input('Novo email: ').strip().lower()

            for c in clientes:
                if c.email.lower() == novo_email and c != cliente:
                    print('ERRO: Esse email já está em uso!')
                    return

            cliente.nome = nome
            cliente.idade = idade
            cliente.email = novo_email

            print('Dados do cliente atualizado com sucesso!')
            sleep(1)
            encontrado = True
            break 

    if not encontrado:
        print('Cliente não encontrado com esse email!')

def remover_cliente(clientes):
    if not clientes:
        print('Não há clientes para remover')
    else:
        email = input('Email da pessoa que deseja remover: ').strip().lower()

        cliente_remover = None

        for cliente in clientes:
            if cliente.email.lower() == email:
                cliente_remover = cliente
                break

        if cliente_remover:
            clientes.remove(cliente_remover)
            print('Cliente removido com sucesso!')
        else:
            print('Não encontrado na lista de cadastros!')
