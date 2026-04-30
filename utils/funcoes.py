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

    nome = str(input('Nome: ')).strip()

    if nome == '':
        print('ERRO: Digite um nome válido.')
        return
    
    idade = input('Idade: ').strip()

    if not idade.isdigit():
        print('ERRO: A idade deve ser um número.')
        return
    
    idade = int(idade)

    if idade <= 0 or idade > 110:
        print('ERRO: Digite uma idade válida.')
        return

    email = str(input('Email: ')).strip().lower()

    if email == '':
        print('ERRO: digite um email válido.')
        return

    if '@' not in email or '.' not in email:
        print('ERRO: digite um email válido.')
        return

    try:
        from banco.conexao import cursor
        comando = "SELECT * FROM cliente WHERE email = %s"
        cursor.execute(comando, (email,))
        resultado = cursor.fetchone()

        if resultado:
            print('ERRO: Essa pessoa já está cadastrada!')
            sleep(1)
        else:
            from banco.conexao import inserir_cliente

            inserir_cliente(nome, idade, email)

            print('Novo cliente adicionado com sucesso!')
            sleep(1)
    
    except Exception as e:
        print('ERRO: Não foi possivel acessar o banco de dados.')
        print(e)


   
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
    try:
        email = input('Email do cliente: ').strip().lower()

    except (KeyboardInterrupt):
        print('\nO usuário não quis informar os dados.')
        return

    except Exception:
        print('ERRO AO INFORMAR OS DADOS.')
        return
    
    try:
        resultado = buscar_cliente(email)
    
    except Exception as e:
        print('ERRO: Não foi possivel acessar o banco de dados.')
        print(e)
        return
    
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

    try:
        email_antigo = input('Email do cliente que deseja alterar os dados: ').strip().lower()
    except KeyboardInterrupt:
        print('\nO usuário não quis informar os dados.')
        return
    except Exception:
        print('ERRO AO INFORMAR OS DADOS.')
        return

    try:
        busca = buscar_cliente(email_antigo)
    except Exception as e:
        print('ERRO: Não foi possivel acessar o banco de dados.')
        print(e)
        return

    if not busca:
        print('USUARIO NÃO ENCONTRADO.')
        return

    print('Cliente encontrado!')

    novo_nome = input('NOVO NOME: ').strip()
    if novo_nome == '':
        print('ERRO: digite um nome válido.')
        return

    nova_idade = input('NOVA IDADE: ').strip()
    if not nova_idade.isdigit():
        print('ERRO: Digite uma idade válida.')
        return

    nova_idade = int(nova_idade)
    if nova_idade <= 0 or nova_idade > 110:
        print('ERRO: Digite uma idade válida.')
        return

    novo_email = input('NOVO EMAIL: ').strip().lower()
    if novo_email == '':
        print('ERRO: digite um email válido.')
        return

    if '@' not in novo_email or '.' not in novo_email:
        print('ERRO: digite um email válido.')
        return

    if novo_email != email_antigo:
        try:
            email_existe = buscar_cliente(novo_email)
        except Exception as e:
            print('ERRO: Não foi possivel acessar o banco de dados.')
            print(e)
            return

        if email_existe:
            print('ERRO: Esse email já está em uso!')
            return

    try:
        atualizado = atualizar_cliente(novo_nome, nova_idade, novo_email, email_antigo)
    except Exception as e:
        print('ERRO: Não foi possivel acessar o banco de dados.')
        print(e)
        return

    if atualizado:
        print('Cliente atualizado com sucesso!')
    else:
        print('Erro ao atualizar cliente!')

def remover_dados():
    from banco.conexao import buscar_cliente, remover_cliente

    while True:
        email_digitado = input('Email da pessoa que deseja remover: ').strip().lower()

        if email_digitado == '':
            print('ERRO: digite um email válido.')
            continue

        if '@' not in email_digitado or '.' not in email_digitado:
            print('ERRO: digite um email válido.')
            continue

        try:
            busca = buscar_cliente(email_digitado)
        except Exception as e:
            print('ERRO: Não foi possivel acessar o banco de dados.')
            print(e)
            return

        if not busca:
            print('Não encontrado na lista de cadastros!')
            continue

        nome, idade, email = busca
        print(f'Cliente encontrado: {nome} | {idade} | {email}')

        continuar = input('Tem certeza que deseja remover? [S/N] ').strip().lower()

        while continuar not in 'sn':
            continuar = input('Tem certeza que deseja remover? [S/N] ').strip().lower()

        if continuar == 'n':
            return

        if continuar == 's':
            break

    try:
        removido = remover_cliente(email_digitado)
    except Exception as e:
        print('ERRO: Não foi possivel acessar o banco de dados.')
        print(e)
        return

    if removido:
        print(f'Cliente: {nome}, Idade: {idade}, Email: {email}\nRemovido com sucesso!')
    else:
        print('Erro ao remover cliente!')
