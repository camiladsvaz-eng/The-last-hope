import pygame
from pathlib import Path

from constants import SCREEN_WIDTH, SCREEN_HEIGHT, CIANO, BRANCO


class Menu:

    def __init__(self, tela):

        self.tela = tela

        # Carrega a imagem de fundo
        pasta = Path(__file__).resolve().parent / "assets"

        self.imagem_fundo = pygame.image.load(
            str(pasta / "menu_inicio.png")
        ).convert()

        self.imagem_fundo = pygame.transform.scale(
            self.imagem_fundo,
            (SCREEN_WIDTH, SCREEN_HEIGHT)
        )

        # Configurações do botão JOGAR
        self.largura_botao = 240
        self.altura_botao = 65

        # Área clicável do botão JOGAR que já existe na imagem
        self.botao_jogar = pygame.Rect(
            420,
            425,
            270,
            105
        )

        # Carrega a imagem do novo botão TUTORIAL
        imagem_tutorial = pygame.image.load(
            str(pasta / "botao_tutorial.png")
        ).convert_alpha()

        self.botao_tutorial = pygame.Rect(
            415,
            540,
            270,
            90
        )

        self.imagem_botao_tutorial = pygame.transform.smoothscale(
            imagem_tutorial,
            self.botao_tutorial.size
        )

        self.fonte = pygame.font.SysFont(
            "arial",
            32,
            bold=True
        )

    def desenhar(self):

        # Desenha a imagem de fundo
        self.tela.blit(self.imagem_fundo, (0, 0))

        # Desenha o botão TUTORIAL
        self.tela.blit(
            self.imagem_botao_tutorial,
            self.botao_tutorial.topleft
        )

    def tratar_eventos(self, evento):

        if evento.type == pygame.MOUSEBUTTONDOWN:

            if evento.button == 1:

                if self.botao_jogar.collidepoint(evento.pos):
                    return True

                if self.botao_tutorial.collidepoint(evento.pos):
                    return "tutorial"

        return False
