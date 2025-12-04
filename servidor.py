from xmlrpc.server import SimpleXMLRPCServer

contatos = []

def adicionar_contato(nome, telefone):
    contatos.append({"nome": nome, "telefone": telefone})
    return f"Contato '{nome}' adicionado!"

def listar_contatos():
    return contatos

def atualizar_contato(indice, nome, telefone):
    try:
        contatos[indice] = {"nome": nome, "telefone": telefone}
        return "Contato atualizado!"
    except IndexError:
        return "Índice inválido."

def excluir_contato(indice):
    try:
        removido = contatos.pop(indice)
        return f"Contato '{removido['nome']}' removido!"
    except IndexError:
        return "Índice inválido."

# Servidor XML-RPC
server = SimpleXMLRPCServer(("localhost", 9000))
print("Servidor iniciado em http://localhost:9000")

server.register_function(adicionar_contato, "adicionar")
server.register_function(listar_contatos, "listar")
server.register_function(atualizar_contato, "atualizar")
server.register_function(excluir_contato, "excluir")

server.serve_forever()