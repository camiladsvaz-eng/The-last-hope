
import pygame

from constants import SCREEN_WIDTH, SCREEN_HEIGHT


class TelaDerrota:

    def __init__(self, tela):

        self.tela = tela

        # Carrega a imagem
        self.imagem_fundo = pygame.image.load(
            "assets/tela_derrota.png"
        ).convert()

        self.imagem_fundo = pygame.transform.scale(
            self.imagem_fundo,
            (SCREEN_WIDTH, SCREEN_HEIGHT)
        )

        # Área clicável do botão
        self.botao_reiniciar = pygame.Rect(
            390,
            445,
            325,
            95
        )

    def desenhar(self):

        self.tela.blit(
            self.imagem_fundo,
            (0, 0)
        )

    def tratar_eventos(self, evento):

        if evento.type == pygame.MOUSEBUTTONDOWN:

            if evento.button == 1:

                if self.botao_reiniciar.collidepoint(evento.pos):
                    return True

        return False
