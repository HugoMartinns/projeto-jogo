class Personagem:
    def __init__(self, nome, vida, nivel):
        self.__nome = nome
        self.__vida = vida
        self.__nivel = nivel

    def get_nome(self):
        return self.__nome
    
    def get_vida(self):
        return self.__vida
    
    def get_nivel(self):
        return self.__nivel
    
    def exibir_detalhes(self):
        return f'Nome: {self.get_nome()}\nVida {self.get_vida()}\nNivel: {self.get_nivel()}'
    
class Heroi(Personagem):
    def __init__(self, nome, vida, nivel, habilidade):
        super().__init__(nome, vida, nivel)
        self.__habilidade = habilidade

    def get_habilidade(self):
        return self.__habilidade
    
    def exibir_detalhes(self):
        return f'{super().exibir_detalhes()}\nHabilidade: {self.get_habilidade()}\n'

class Inimigo(Personagem):
    def __init__(self, nome, vida, nivel, tipo):
        super().__init__(nome, vida, nivel)
        self.__tipo = tipo

    def get_tipo(self):
        return self.__tipo
    
    def exibir_detalhes(self):
        return f'{super().exibir_detalhes()}\nTipo: {self.get_tipo()}\n'
    
class Jogo:
    """Classe orquetradora do jogo"""

    def __init__(self):
        self.heroi = Heroi(nome='Heroi', vida=100, nivel=5, habilidade='Super forca')
        self.inimigo = Inimigo(nome='Morcego', vida=80, nivel=6, habilidade='voador mortal')

    def iniciar_batalha(self):
        """Fazer a gestao da batalha em turnos"""

        print('Inicializando a Batalha')
        while self.heroi.get_vida() > 0 and self.inimigo.get_vida() > 0:
            print('\nDetalhes dos Personagens:')
            print(self.heroi.exibir_detalhes())
            print(self.inimigo.exibir_detalhes())
    
