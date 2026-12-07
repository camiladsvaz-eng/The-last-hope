import pygame
import random

from constants import SCREEN_WIDTH, SCREEN_HEIGHT, FPS
from fase_espacial.nave import Nave
from fase_terrestre.fase_terrestre import FaseTerrestre
from sistema_coleta.coletaveis import Cristal, PecaTecnologica, Planeta1
from sistema_coleta.gerenciador_coletas import GerenciadorColetas
from fase_espacial.inimigos_espaciais import GerenciadorOndas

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

        # Controle das fases
        self.fase_atual = "espacial"

        # Fase espacial
        self.nave = Nave(375, 500)
        self.planeta1 = Planeta1(680, 20)

        # Sistema de inimigos espaciais
        self.gerenciador_ondas = GerenciadorOndas()

        # Sistema de energia da nave
        self.energia_maxima = 100
        self.energia = self.energia_maxima
        self.fonte_energia = pygame.font.SysFont("arial", 16, bold=True)

        # Sistema de coleta
        self.gerenciador_coletas = GerenciadorColetas(
            fase_inicial="espaco",
            altura_tela=self.altura
        )

        self.iniciar_coletas_espaciais()

        # Fase terrestre
        self.fase_terrestre = None

    def iniciar_coletas_espaciais(self):

        # Adiciona três cristais
        for _ in range(3):

            x = random.randint(60, self.largura - 60)
            y = random.randint(-120, 120)

            cristal = Cristal(
                x,
                y,
                velocidade_y=2
            )

            self.gerenciador_coletas.adicionar_coletavel(cristal)

        # Adiciona duas peças tecnológicas
        for _ in range(2):

            x = random.randint(60, self.largura - 60)
            y = random.randint(-120, 120)

            peca = PecaTecnologica(
                x,
                y,
                velocidade_y=2
            )

            self.gerenciador_coletas.adicionar_coletavel(peca)

    def processar_eventos(self):

        for evento in pygame.event.get():

            if evento.type == pygame.QUIT:
                self.rodando = False

            elif evento.type == pygame.KEYDOWN:

                if evento.key == pygame.K_ESCAPE:
                    self.rodando = False

            if self.fase_atual == "terrestre":
                self.fase_terrestre.tratar_eventos(evento)

    def mudar_fase(self):

        if self.fase_atual == "espacial":

            print("Iniciando fase terrestre!")

            self.fase_atual = "terrestre"

            # Limpa os coletáveis espaciais
            self.gerenciador_coletas.definir_fase("terrestre")

            self.fase_terrestre = FaseTerrestre(
                self.largura,
                self.altura,
                self.gerenciador_coletas
            )

    def atualizar(self):

        if self.fase_atual == "espacial":

            teclas = pygame.key.get_pressed()

            self.nave.mover(
                teclas,
                self.largura,
                self.altura)

            if teclas[pygame.K_SPACE]:
                self.nave.disparar()

            self.nave.atualizar_projeteis()

            # Atualiza inimigos e verifica danos recebidos
            dano = self.gerenciador_ondas.atualizar(
                self.nave,
                self.nave.projeteis)
            
            # Cada ponto de dano reduz 5% da energia
            self.energia -= dano * 5
            self.energia = max(0, self.energia)

            # Atualiza os coletáveis e verifica colisões com a nave
            coletas = self.gerenciador_coletas.atualizar(self.nave)

            if "peca_tecnologica" in coletas:
                self.nave.ativar_powerup()

            if self.nave.rect.colliderect(self.planeta1.retangulo):
                self.mudar_fase()

        elif self.fase_atual == "terrestre":

            self.fase_terrestre.atualizar()

    def desenhar(self):

        if self.fase_atual == "espacial":

            self.tela.fill((10, 10, 30))

            self.planeta1.desenhar(self.tela)

            # Desenha coletáveis e painel de contagem
            self.gerenciador_coletas.desenhar(self.tela)

            # Desenha a nave
            self.nave.desenhar(self.tela)

            # Desenha os disparos da nave
            self.nave.desenhar_projeteis(self.tela)

            # Desenha inimigos, chefe e projéteis inimigos
            self.gerenciador_ondas.desenhar(self.tela)

            # Desenha a barra de energia
            self.desenhar_barra_energia()

        elif self.fase_atual == "terrestre":

            self.fase_terrestre.desenhar(self.tela)

        pygame.display.flip()

    def desenhar_barra_energia(self):
        # Texto da energia
        texto = self.fonte_energia.render(
            f"ENERGIA: {self.energia}%", True, (255, 255, 255)
        )
        self.tela.blit(texto, (22, 170))

        # Fundo da barra
        pygame.draw.rect(self.tela, (70, 70, 70), (22, 195, 200, 20))

        # Preenchimento proporcional à energia
        largura_preenchida = int(200 * self.energia / self.energia_maxima)

        if self.energia > 60:
            cor = (0, 200, 0)
        elif self.energia > 30:
            cor = (255, 200, 0)
        else:
            cor = (220, 0, 0)

        pygame.draw.rect(
            self.tela, cor, (22, 195, largura_preenchida, 20)
        )

        # Contorno da barra
        pygame.draw.rect(self.tela, (255, 255, 255), (22, 195, 200, 20), 2)

    def executar(self):

        while self.rodando:

            self.processar_eventos()

            self.atualizar()

            self.desenhar()

            self.relogio.tick(self.fps)

        pygame.quit()
