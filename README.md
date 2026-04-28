# 🧾 Sistema de Gerenciamento de Clientes (Python + MySQL)

Projeto desenvolvido em Python com integração ao banco de dados MySQL para gerenciamento de clientes via terminal.

---

## 📌 Descrição

Este sistema permite cadastrar, listar, buscar, atualizar e remover clientes utilizando Python e SQL.

O projeto foi criado com foco em praticar a integração entre aplicação e banco de dados, simulando um sistema real de CRUD.

---

## ⚙️ Funcionalidades

* ➕ Cadastro de clientes no banco de dados
* 📋 Listagem completa de clientes
* 🔍 Busca de cliente por email
* ✏️ Atualização de dados (nome, idade e email)
* ❌ Remoção de clientes
* 🔒 Validação para evitar emails duplicados

---

## 🛠️ Tecnologias utilizadas

* Python
* MySQL
* SQL (SELECT, INSERT, UPDATE, DELETE)
* Biblioteca `mysql.connector`

---

## 📁 Estrutura do projeto

```text
main.py

banco/
    conexao.py

utils/
    funcoes.py

sistema/
    sistema.py
```

---

## ▶️ Como executar o projeto

### 1. Clonar o repositório

```bash
git clone <url-do-repositorio>
```

---

### 2. Configurar o banco de dados MySQL

Crie o banco:

```sql
CREATE DATABASE cadastro_clientes;
```

Crie a tabela:

```sql
CREATE TABLE cliente (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100),
    idade INT,
    email VARCHAR(100) UNIQUE
);
```

---

### 3. Configurar conexão

No arquivo `banco/conexao.py`, ajuste:

* host
* user
* password
* database

---

### 4. Executar o sistema

```bash
python main.py
```

---

## 🧠 Conceitos aplicados

Durante o desenvolvimento, foram utilizados:

* Integração entre Python e MySQL
* Execução de comandos SQL via `cursor.execute()`
* Uso de parâmetros (`%s`) para evitar problemas em queries
* Operações CRUD completas
* Validação de dados (email duplicado)
* Uso de `cursor.rowcount` para verificar sucesso de operações
* Organização do projeto em módulos

---

## 🚧 Melhorias futuras

* Implementar tratamento de erros com `try/except`
* Melhorar organização em camadas (separação mais clara de responsabilidades)
* Criar interface gráfica ou API
* Adicionar logs de operações
* Melhorar validações de entrada

---

## 👨‍💻 Autor

Desenvolvido por Davi Brito como parte dos estudos em Python e SQL.

---

## 📈 Status do projeto

🚀 Em desenvolvimento — melhorias contínuas sendo aplicadas conforme evolução nos estudos.
