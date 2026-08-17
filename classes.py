class Contato():
    def __init__(self, nome:str, telefone:str, email:str, favorito:bool = False):
        self.nome = nome
        self.telefone = telefone
        self.email = email
        self.favorito = favorito

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, novo_nome):
        if not novo_nome.strip(): # Verifica se o nome é vazio ou com espaços em branco
            raise ValueError("O nome não pode ser vazio.")
        self._nome = novo_nome

    @property
    def telefone(self):
        return self._telefone

    @telefone.setter
    def telefone(self, novo_telefone):
        if not novo_telefone.strip(): # Verifica se o telefone é vazio ou com espaços em branco
            raise ValueError("O telefone não pode ser vazio.")
        self._telefone = novo_telefone

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, novo_email):
        if not novo_email.strip(): # Verifica se o email é vazio ou com espaços em branco
            raise ValueError("O email não pode ser vazio.")
        self._email = novo_email

    def alterar_favorito(self):
        self.favorito = not self.favorito

    def to_dict(self):
        return {
            "nome": self.nome,
            "telefone": self.telefone,
            "email": self.email,
            "favorito": self.favorito
        }


class Agenda():
    def __init__(self):
        self.contatos = []

    def adicionar_contato(self, contato: Contato):
        self.contatos.append(contato)

    def listar_contatos(self):
        return self.contatos

    def buscar_contato(self, nome: str):
        for contato in self.contatos:
            if contato.nome.lower() == nome.lower():
                return contato
        return None

    def remover_contato(self, nome: str):
        contato = self.buscar_contato(nome)
        if contato:
            self.contatos.remove(contato)
            return True
        return False

    def editar_contato(self, nome: str, novo_nome: str = None, novo_telefone: str = None, novo_email: str = None):
        contato = self.buscar_contato(nome)
        if contato:
            if novo_nome:
                contato.nome = novo_nome
            if novo_telefone:
                contato.telefone = novo_telefone
            if novo_email:
                contato.email = novo_email
            return True
        return False

    def alternar_favorito(self, nome: str):
        contato = self.buscar_contato(nome)
        if contato:
            contato.alterar_favorito()
            return True
        return False

    def listar_favoritos(self):
        return [contato for contato in self.contatos if contato.favorito]

    def salvar_dados(self, arquivo: str):
        import json
        with open(arquivo, 'w') as f:
            json.dump([contato.to_dict() for contato in self.contatos], f)

    def carregar_dados(self, arquivo: str):
        import json
        try:
            with open(arquivo, 'r') as f:
                contatos_data = json.load(f)
                self.contatos = [Contato(**data) for data in contatos_data]
        except FileNotFoundError:
            self.contatos = []