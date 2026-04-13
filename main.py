from sistema.sistema import Cliente
from utils import funcoes

clientes = []
while True:
    funcoes.menu()  #MENU DE OPÇOES

    opc = int(input('Qual opção você deseja? '))

    if opc == 1: # CADASTRAR
        funcoes.cadastrar(clientes)

    elif opc == 2:
        funcoes.listar_clientes(clientes)
    
    elif opc == 3:
        funcoes.buscar_email(clientes)
    
    elif opc == 4:
        funcoes.atualizar_dados(clientes)
    
    elif opc == 5:
        funcoes.remover_cliente(clientes)

    elif opc == 6:
        print('ENCERRANDO... VOLTE SEMPRE')
        break
    
    else:
        print('OPÇÃO INVÁLIDA')

 
