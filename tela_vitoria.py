import pygame

from constants import SCREEN_WIDTH, SCREEN_HEIGHT

class TelaVitoria:

    def __init__(self, tela):

        self.tela = tela

        # Carrega a imagem
        self.imagem_fundo = pygame.image.load(
            "assets/tela_vitoria.png"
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
        
        # Botao menu
        self.imagem_botao_menu = pygame.image.load(
            "assets/voltar_menu.png"
        ).convert_alpha()

        self.imagem_botao_menu = pygame.transform.scale(
            self.imagem_botao_menu,
            (325, 95)
        )

        self.botao_menu = pygame.Rect(
            387,
            530,
            325,
            95
        )

    def desenhar(self):

        self.tela.blit(
            self.imagem_fundo,
            (0, 0)
        )
        self.tela.blit(
            self.imagem_botao_menu,
            self.botao_menu
        )

    def tratar_eventos(self, evento):

        if evento.type == pygame.MOUSEBUTTONDOWN:

            if evento.button == 1:

                if self.botao_reiniciar.collidepoint(evento.pos):
                    return True

                if self.botao_menu.collidepoint(evento.pos):
                    return "menu"

        return False
