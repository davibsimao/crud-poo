from sistema.sistema import Cliente
from time import sleep

def menu ():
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
    nome = str(input('Nome: '))
    idade = int(input('Idade: '))
    email = str(input('Email: '))

    ja_existe = False
    for cliente in clientes:
        if cliente.email == email:
            print('ERRO: Essa pessoa já está cadastrada!')
            sleep(1)
            ja_existe = True
            
            break

    if not ja_existe:
        novo_cliente = Cliente(nome , idade , email)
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
    email = str(input('Email do cliente: '))

    encontrado = False

    for cliente in clientes:
        if cliente.email == email:
            print(f'''Cliente encontrado: \nnome: {cliente.nome} | idade: {cliente.idade}  ''')
            encontrado = True

    if not encontrado:
        print('Cliente não cadastrado!')

def atualizar_dados(clientes):
    print('-'*50)
    print(f'{"ATUALIZANDO DADOS".center(50)}')
    print('-'*50)
    email_alt = str(input('Email que deseja alterar os dados: '))

    encontrado = False

    for cliente in clientes:
        if email_alt.upper() == cliente.email.upper():
            nome = str(input('Novo nome:'))
            idade = int(input('Nova idade: '))
            email = str(input('Novo email: '))
            cliente.nome = nome
            cliente.idade = idade
            cliente.email = email
            print('Dados do cliente atualizado com sucesso! ')
            sleep(1)
            encontrado = True

    if not encontrado:
        print('Email inválido!')

def remover_cliente(clientes):
    if not clientes:
            print('Não há clientes para remover')
    else:
        email = str(input('Email da pessoa que deseja remover: '))
                    
        encontrado = False
        for cliente in clientes:
            if cliente.email.upper() == email.upper():
                clientes.remove(cliente)
                print('Cliente removido com sucesso! ')
                encontrado = True

        if not encontrado:
            print('Não encontrado na lista de cadastros!')
        





