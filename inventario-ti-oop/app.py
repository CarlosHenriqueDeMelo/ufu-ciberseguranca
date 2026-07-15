from flask import Flask, request, jsonify, render_template
from database import *
from modelos import Ativo, Vulnerabilidade

app = Flask(__name__)
app.config["JSON_ENSURE_ASCII"] = False

inicializar_banco()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ativos", methods=["GET"])
def listar_ativos():
    ativos = listar_todos_ativos()
    return jsonify(ativos)

@app.route("/ativos/<int:id>", methods=["GET"])
def buscar(id):
    ativo = buscar_ativo(id)
    if ativo is None:
        return jsonify({"erro": "Ativo não encontrado"}), 404
    return jsonify(ativo)

@app.route("/ativos/nome/<nome>", methods=["GET"])
def buscar_por_nome(nome):
    ativo = buscar_ativo_por_nome(nome)
    if ativo is None:
        return jsonify({"erro": "Ativo não encontrado"}), 404
    return jsonify(ativo)

@app.route("/ativos", methods=["POST"])
def cadastrar():
    try:
        dados = request.json
        if buscar_ativo(dados["id"]) is not None:
            return jsonify({"erro": "ID já cadastrado!"}), 400
        ativo = Ativo(dados["id"], dados["nome"], dados["responsavel"], dados["setor"], dados["tipo"])
        salvar_ativo(ativo)
        return jsonify({"mensagem": "Ativo cadastrado!"}), 201
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

@app.route("/ativos/<int:id>", methods=["PUT"])
def atualizar(id):
    try:
        if buscar_ativo(id) is None:
            return jsonify({"erro": "Ativo não encontrado"}), 404
        dados = request.json
        atualizar_ativo(id, dados["nome"], dados["responsavel"], dados["setor"], dados["tipo"])
        return jsonify({"mensagem": "Ativo atualizado!"})
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

@app.route("/ativos/<int:id>", methods=["DELETE"])
def remover(id):
    try:
        if buscar_ativo(id) is None:
            return jsonify({"erro": "Ativo não encontrado!"}), 404
        remover_ativo(id)
        return jsonify({"mensagem": "Ativo removido!"})
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

@app.route("/vulnerabilidades", methods=["POST"])
def cadastrar_vuln():
    try:
        dados = request.json
        if buscar_ativo(dados["id_ativo"]) is None:
            return jsonify({"erro": "Ativo não encontrado!"}), 404
        vuln = Vulnerabilidade(dados["id_ativo"], dados["descricao"], dados["categoria"], dados["severidade"], dados["status"])
        salvar_vulnerabilidade(vuln)
        return jsonify({"mensagem": "Vulnerabilidade cadastrada!"}), 201
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

@app.route("/vulnerabilidades/<int:id_ativo>", methods=["GET"])
def listar_vulns(id_ativo):
    if buscar_ativo(id_ativo) is None:
        return jsonify({"erro": "Ativo não encontrado!"}), 404
    vulns = carregar_vulnerabilidades(id_ativo)
    return jsonify(list(vulns.values()))

@app.route("/vulnerabilidades/<int:id_vuln>", methods=["DELETE"])
def remover_vuln(id_vuln):
    try:
        remover_vulnerabilidade(id_vuln)
        return jsonify({"mensagem": "Vulnerabilidade removida!"})
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
