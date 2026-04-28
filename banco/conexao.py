import mysql.connector 

conexao = mysql.connector.connect(
    host= 'localhost',
    user= 'root',
    password= 'mysql123',
    database= 'cadastro_clientes'
)

cursor = conexao.cursor()

def inserir_cliente(nome, idade, email): 
    comando = 'INSERT INTO cliente (NOME, IDADE, EMAIL) VALUES (%s, %s, %s)'
    valores = (nome, idade, email)

    cursor.execute(comando, valores)
    conexao.commit()

def listar_clientes():
    comando = 'SELECT NOME, IDADE, EMAIL FROM CLIENTE'
    cursor.execute(comando)
    resultado = cursor.fetchall()
    return resultado

def buscar_cliente(email):
    comando = 'SELECT NOME, IDADE, EMAIL FROM CLIENTE WHERE EMAIL = %s'
    cursor.execute(comando, (email,))
    resultado = cursor.fetchone()
    return resultado

def atualizar_cliente(nome, idade, novo_email, email_antigo):
    comando = 'UPDATE cliente SET nome = %s, idade = %s, email = %s WHERE email = %s'
    valores = (nome, idade, novo_email, email_antigo)

    cursor.execute(comando, valores)
    conexao.commit()

    if cursor.rowcount > 0:
        return True
    else:
        return False
    
def remover_cliente(email):
    comando = 'DELETE FROM cliente WHERE email = %s'
    cursor.execute(comando, (email,))
    conexao.commit()

    if cursor.rowcount > 0:
        return True
    else:
        return False
