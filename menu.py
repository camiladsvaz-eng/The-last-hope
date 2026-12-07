
import pygame

from constants import SCREEN_WIDTH, SCREEN_HEIGHT, CIANO, BRANCO


class Menu:

    def __init__(self, tela):

        self.tela = tela

        # Carrega a imagem de fundo
        self.imagem_fundo = pygame.image.load(
            "assets/menu_inicio.png"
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

        self.fonte = pygame.font.SysFont(
            "arial",
            32,
            bold=True
        )

    
    def desenhar(self):

        # Desenha somente a imagem de fundo
        self.tela.blit(self.imagem_fundo, (0, 0))


    def tratar_eventos(self, evento):

        if evento.type == pygame.MOUSEBUTTONDOWN:

            if evento.button == 1:

                if self.botao_jogar.collidepoint(evento.pos):
                    return True

        return False
