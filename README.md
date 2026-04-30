# 🧾 Sistema de Gerenciamento de Clientes (Python + MySQL)

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Status](https://img.shields.io/badge/Status-Concluído-brightgreen?style=for-the-badge)

Projeto desenvolvido em Python com POO, utilizando MySQL para armazenar e gerenciar dados de clientes pelo terminal.

---

## 📌 Descrição

O sistema permite realizar operações de CRUD: criar, listar, buscar, atualizar e remover clientes.

Também conta com validações de nome, idade e email, além de integração com banco de dados MySQL.


---

## 🚀 Funcionalidades

- Cadastrar novos clientes
- Listar clientes cadastrados
- Buscar cliente por email
- Atualizar dados de um cliente
- Remover cliente do banco de dados
- Validação de nome, idade e email
- Integração com banco de dados MySQL

---

## 🛠️ Tecnologias utilizadas

- Python
- MySQL
- mysql-connector-python
- Programação Orientada a Objetos
- Git e GitHub

---

## 📁 Estrutura do projeto

```text
CRUDpoo/
├── main.py
├── banco/
│   └── conexao.py
├── sistema/
│   └── sistema.py
└── utils/
    └── funcoes.py
```

---

## 🧱 Banco de dados

Antes de executar o projeto, crie o banco de dados e a tabela no MySQL:

```sql
CREATE DATABASE cadastro_clientes;

USE cadastro_clientes;

CREATE TABLE cliente (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    idade INT NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE
);
```

Depois, configure a conexão no arquivo `banco/conexao.py` com os dados do seu MySQL:

```python
conexao = mysql.connector.connect(
    host='localhost',
    user='root',
    password='sua_senha',
    database='cadastro_clientes'
)
```

---

## ▶️ Como executar

1. Clone o repositório:

```bash
git clone https://github.com/davibsimao/CRUDpoo.git
```

2. Acesse a pasta do projeto:

```bash
cd CRUDpoo
```

3. Instale a dependência necessária:

```bash
pip install mysql-connector-python
```

4. Execute o projeto:

```bash
python main.py
```

---

## 💻 Menu do sistema

Ao executar o programa, o usuário pode escolher entre as opções:

```text
[ 1 ] Criar cliente
[ 2 ] Listar clientes
[ 3 ] Buscar por email
[ 4 ] Atualizar dados
[ 5 ] Remover cliente
[ 6 ] Sair do programa
```

---

## 📌 Sobre o projeto

Esse projeto foi criado com o objetivo de praticar Python, Programação Orientada a Objetos, organização de código em módulos e integração com banco de dados MySQL.

Ele simula um sistema simples de cadastro de clientes, aplicando operações básicas de persistência de dados em um banco relacional.

---

## 👨‍💻 Autor

Desenvolvido por Davi Simão.
