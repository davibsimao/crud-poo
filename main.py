from sistema.sistema import Cliente
from utils import funcoes

while True:
    funcoes.menu()  
    try:
        opc = int(input('Qual opção você deseja? '))
    except (ValueError):
        print('ERRO: Opção inválida.')
        continue
    
    except(KeyboardInterrupt):
        print('Encerrando por solicitação do usuário...')
        break

    if opc == 1: 
        funcoes.cadastrar()

    elif opc == 2:
        funcoes.mostrar_clientes()
    
    elif opc == 3:
        funcoes.buscar_email()
    
    elif opc == 4:
        funcoes.atualizar_dados()
    
    elif opc == 5:
        funcoes.remover_dados()

    elif opc == 6:
        print('ENCERRANDO... VOLTE SEMPRE')
        break

    else:
        print('ERRO: Opção inválida')

 
