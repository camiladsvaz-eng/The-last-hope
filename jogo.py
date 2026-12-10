import pygame

from pathlib import Path
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, FPS
from fase_terrestre.fase_terrestre import FaseTerrestre
from fase_espacial.fase_espacial import FaseEspacial
from fase_terrestre.tutorial import Tutorial
from sistema_coleta.gerenciador_coletas import GerenciadorColetas
from menu import Menu
from tela_derrota import TelaDerrota
from tela_vitoria import TelaVitoria

class Jogo:

    def __init__(self):

        pygame.init()

        self.largura = SCREEN_WIDTH
        self.altura = SCREEN_HEIGHT

        self.tela = pygame.display.set_mode(
            (self.largura, self.altura)
        )

        pygame.display.set_caption("THE LAST HOPE")

        self.relogio = pygame.time.Clock()
        self.fps = FPS

        self.rodando = True

        # Carregamento dos sons
        pasta_sons = Path(__file__).resolve().parent / "assets" / "sons"

        self.musica_espacial = str(pasta_sons / "musica_espacial.mp3")
        self.musica_terrestre = str(pasta_sons / "musica_terrestre.mp3")
        pasta_sons = Path(__file__).resolve().parent / "assets" / "sons"
        self.musica_tutorial = str(pasta_sons / "tutorial.mp3")

        self.som_vitoria = pygame.mixer.Sound(
            str(pasta_sons / "vitoria.mp3")
        )

        self.som_derrota = pygame.mixer.Sound(
            str(pasta_sons / "derrota.mp3")
        )

        self.som_transicao = pygame.mixer.Sound(
            str(pasta_sons / "transicao.mp3")
        )

        # Controle das fases
        self.fase_atual = "menu"   

        # Tela inicial
        self.menu = Menu(self.tela)
        pasta_sons = Path(__file__).resolve().parent / "assets" / "sons"
        self.musica_menu = str(pasta_sons / "menu.mp3")
        pygame.mixer.music.load(self.musica_menu)
        pygame.mixer.music.play(-1)

        # Tela de derrota
        self.tela_derrota = TelaDerrota(self.tela)

        # Tela de vitória
        self.tela_vitoria = TelaVitoria(self.tela)

        # Sistema de coleta
        self.gerenciador_coletas = GerenciadorColetas(
            fase_inicial="espaco",
            altura_tela=self.altura
        )

        # Cria a fase espacial
        self.fase_espacial = FaseEspacial(
            self.largura,
            self.altura,
            self.gerenciador_coletas
        )

        # Inicializa os coletáveis espaciais
        self.fase_espacial.iniciar_coletas()

        # Fase terrestre
        self.fase_terrestre = None

        # Tutorial
        self.tutorial = None
   
    def tocar_musica(self, musica):

        pygame.mixer.music.stop()
        pygame.mixer.music.load(musica)
        pygame.mixer.music.play(-1)

    def reiniciar_partida(self):

        print("Reiniciando THE LAST HOPE...")

        # Volta para a fase espacial
        self.fase_atual = "espacial"
        self.tocar_musica(self.musica_espacial)

        # Recria o sistema de coletas
        self.gerenciador_coletas = GerenciadorColetas(
            fase_inicial="espaco",
            altura_tela=self.altura
        )

        # Cria a fase espacial
        self.fase_espacial = FaseEspacial(
            self.largura,
            self.altura,
            self.gerenciador_coletas
        )

        # Inicializa os coletáveis espaciais
        self.fase_espacial.iniciar_coletas()

        # Descarta a fase terrestre anterior
        self.fase_terrestre = None

        print("Partida reiniciada com sucesso!")

    def processar_eventos(self):

        for evento in pygame.event.get():

            if evento.type == pygame.QUIT:
                self.rodando = False
                continue

            # ESC volta ao menu quando estiver no tutorial.
            # Nas demais telas, mantém o comportamento original.
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    if self.fase_atual == "tutorial":
                        pygame.mixer.music.stop()
                        self.fase_atual = "menu"
                        self.tutorial = None
                        continue
                    else:
                        self.rodando = False
                        continue

            # Eventos da tela inicial
            if self.fase_atual == "menu":

                resultado = self.menu.tratar_eventos(evento)

                if resultado is True:
                    pygame.mixer.music.stop()
                    self.fase_atual = "espacial"
                    self.tocar_musica(self.musica_espacial)

                elif resultado == "tutorial":
                    pygame.mixer.music.stop()
                    self.tutorial = Tutorial(
                        self.largura,
                        self.altura
                    )
                    self.fase_atual = "tutorial"
                    pygame.mixer.music.load(self.musica_tutorial)
                    pygame.mixer.music.play(-1)

            # Eventos do tutorial
            elif self.fase_atual == "tutorial":

                self.tutorial.tratar_eventos(evento)

            # Eventos da fase terrestre
            elif self.fase_atual == "terrestre":

                self.fase_terrestre.tratar_eventos(evento)

            # Eventos da tela de derrota
            elif self.fase_atual == "derrota":

                resultado = self.tela_derrota.tratar_eventos(evento)

                if resultado == "menu":
                    self.reiniciar_partida()
                    self.fase_atual = "menu"
                    pygame.mixer.music.load(self.musica_menu)
                    pygame.mixer.music.play(-1)

                elif resultado is True:
                    self.reiniciar_partida()

            # Eventos da tela de vitória
            elif self.fase_atual == "vitoria":

                resultado = self.tela_vitoria.tratar_eventos(evento)

                if resultado == "menu":
                    self.reiniciar_partida()
                    self.fase_atual = "menu"
                    pygame.mixer.music.load(self.musica_menu)
                    pygame.mixer.music.play(-1)

                elif resultado is True:
                    self.reiniciar_partida()

    def mudar_fase(self):

        if self.fase_atual == "espacial":

            print("Iniciando fase terrestre!")

            self.fase_atual = "terrestre"
            self.som_transicao.play()
            self.tocar_musica(self.musica_terrestre)

            # Limpa os coletáveis espaciais
            self.gerenciador_coletas.definir_fase("terrestre")

            self.fase_terrestre = FaseTerrestre(
                self.largura,
                self.altura,
                self.gerenciador_coletas
            )

    def atualizar(self):

        if self.fase_atual == "menu":
            return

        if self.fase_atual == "tutorial":
            self.tutorial.atualizar()
            return


        if self.fase_atual == "espacial":

            # Atualiza todos os elementos da fase espacial
            self.fase_espacial.atualizar()

            # Verifica se a energia acabou
            if self.fase_espacial.energia <= 0:
                self.fase_atual = "derrota"
                pygame.mixer.music.stop()
                self.som_derrota.play()
                return
            
            # Verifica se chegou o momento de mudar de fase
            if self.fase_espacial.transicao_concluida:
                self.mudar_fase()


        elif self.fase_atual == "terrestre":

            self.fase_terrestre.atualizar()

            if not self.fase_terrestre.jogador.esta_vivo():

                self.fase_atual = "derrota"
                pygame.mixer.music.stop()
                self.som_derrota.play()

            elif self.fase_terrestre.fase_concluida:

                self.fase_atual = "vitoria"
                pygame.mixer.music.stop()
                self.som_vitoria.play()

    def desenhar(self):

        if self.fase_atual == "menu":

            self.menu.desenhar()

        elif self.fase_atual == "espacial":

            self.fase_espacial.desenhar(self.tela)

        elif self.fase_atual == "terrestre":

            self.fase_terrestre.desenhar(self.tela)

        elif self.fase_atual == "tutorial":

            self.tutorial.desenhar(self.tela)

        elif self.fase_atual == "derrota":

            self.tela_derrota.desenhar()

        elif self.fase_atual == "vitoria":

            self.tela_vitoria.desenhar()

        pygame.display.flip()

    def executar(self):

        while self.rodando:

            self.processar_eventos()

            self.atualizar()

            self.desenhar()

            self.relogio.tick(self.fps)

        pygame.quit()