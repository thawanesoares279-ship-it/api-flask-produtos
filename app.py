from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

ARQUIVO = 'produtos.json'

# ROTA INICIAL
@app.route('/')
def home():
    return "API de produtos funcionando!"

# LER DADOS
def ler_dados():
    if not os.path.exists(ARQUIVO):
        return []
    with open(ARQUIVO, 'r', encoding='utf-8') as f:
        return json.load(f)

# SALVAR DADOS
def salvar_dados(dados):
    with open(ARQUIVO, 'w', encoding='utf-8') as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)

# CREATE (POST)
@app.route('/produtos', methods=['POST'])
def criar_produto():
    dados = ler_dados()
    novo = request.json

    # Validação
    if not novo or 'nome' not in novo or 'preco' not in novo:
        return jsonify({"erro": "Envie nome e preco"}), 400

    novo['id'] = len(dados) + 1
    dados.append(novo)
    salvar_dados(dados)

    return jsonify(novo), 201

# READ (GET)
@app.route('/produtos', methods=['GET'])
def listar_produtos():
    return jsonify(ler_dados())

# UPDATE (PUT)
@app.route('/produtos/<int:id>', methods=['PUT'])
def atualizar_produto(id):
    dados = ler_dados()
    atualizacao = request.json

    for produto in dados:
        if produto['id'] == id:
            produto.update(atualizacao)
            salvar_dados(dados)
            return jsonify(produto)

    return jsonify({"erro": "Produto não encontrado"}), 404

# DELETE (DELETE)
@app.route('/produtos/<int:id>', methods=['DELETE'])
def deletar_produto(id):
    dados = ler_dados()
    novos = [p for p in dados if p['id'] != id]

    if len(novos) == len(dados):
        return jsonify({"erro": "Produto não encontrado"}), 404

    salvar_dados(novos)
    return jsonify({"mensagem": "Produto removido com sucesso"})

# RODAR SERVIDOR
if __name__ == '__main__':
    app.run(debug=True)