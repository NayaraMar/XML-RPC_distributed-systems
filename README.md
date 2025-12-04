# Sistema de Gerenciamento de Contatos via XML-RPC

Este projeto implementa um sistema simples de gerenciamento de contatos usando **XML-RPC**. Ele é dividido em:

- **Servidor (`servidor.py`)** – Mantém a lista de contatos e expõe operações via XML-RPC.
- **Cliente (`cliente.py`)** – Interface de linha de comando que consome os serviços do servidor.
- **Modelo (`modelo.py`)** – Contém a classe `Contato` com construtor.

O servidor armazena os contatos em uma lista de dicionários e permite:
- Adicionar contato
- Listar contatos
- Atualizar contato por índice
- Excluir contato por índice

## Requisitos
- Python 3.x
- Nenhuma dependência externa

---

## Executar

### Iniciar o Servidor
Execute:
```bash
python servidor.py
```
Saída esperada:
```
Servidor iniciado em http://localhost:9000
```

### Executar o Cliente
Em outro terminal:
```bash
python cliente.py
```
O menu aparecerá:
```
=== MENU ===
1 - Adicionar contato
2 - Listar contatos
3 - Atualizar contato
4 - Excluir contato
0 - Sair
```

---

## Exemplo de Uso
### Adicionar
```
Nome: aaa
Telefone: 9999-0000
Contato 'aaa' adicionado!
```

### Listar
```
0 - aaa (9999-0000)
1 - bbb (8888-1111)
```

### Atualizar
```
Índice: 0
Novo nome: ccc
Novo telefone: 9999-2222
Contato atualizado!
```

# README in English

This project implements a simple contact management system using **XML-RPC** in Python. It includes:

- **Server (`servidor.py`)** – Stores contacts and exposes XML-RPC operations.
- **Client (`cliente.py`)** – A command-line interface to interact with the server.
- **Model (`modelo.py`)** – Contains the `Contato` class.

---

## Features
- Add contact
- List contacts
- Update contact by index
- Delete contact by index

## Requirements
- Python 3.x
- No external dependencies

---

## How to Run

### Start the Server
```bash
python servidor.py
```
Expected:
```
Servidor iniciado em http://localhost:9000
```

### Run the Client
```bash
python cliente.py
```
Menu:
```
=== MENU ===
1 - Add contact
2 - List contacts
3 - Update contact
4 - Delete contact
0 - Exit
```

---

## Usage Example
### Add
```
Name: aaa
Phone: 5555-1111
Contact 'aaa' added!
```

### List
```
0 - aaa (5555-1111)
1 - bbb (4444-2222)
```

### Update
```
Index: 0
New name: ccc
New phone: 5555-9999
Contact updated!
```

## Colaboradores
| Nome | Perfil |
|------|--------|
| ![Avatar](https://github.com/nayaraMar.png?size=80) <br> **nayaraMar** | https://github.com/nayaraMar |
| ![Avatar](https://github.com/juliadinizvld.png?size=80) <br> **juliadinizvld** | https://github.com/juliadinizvld |


