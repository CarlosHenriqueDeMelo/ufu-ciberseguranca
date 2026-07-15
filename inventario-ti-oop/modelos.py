from enums import TipoAtivo, SeveridadeVuln, StatusVuln

class Ativo:
    def __init__(self, id, nome, responsavel, setor, tipo):
        self.id = id
        self.nome = nome
        self.responsavel = responsavel
        self.setor = setor
        self.tipo = tipo

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "responsavel": self.responsavel,
            "setor": self.setor,
            "tipo": self.tipo
        }

class Vulnerabilidade:
    def __init__(self, id_ativo, descricao, categoria, severidade, status):
        self.id_ativo = id_ativo
        self.descricao = descricao
        self.categoria = categoria
        self.severidade = severidade
        self.status = status

    def to_dict(self):
        return {
            "id_ativo": self.id_ativo,
            "descricao": self.descricao,
            "categoria": self.categoria,
            "severidade": self.severidade,
            "status": self.status
        }