
import pygame
from pathlib import Path
from .jogador import Jogador
from .inimigos_terrestres import InimigoTerrestre


class Tutorial:

    def __init__(self, largura_tela, altura_tela):

        self.largura_tela = largura_tela
        self.altura_tela = altura_tela
        self.concluido = False
        self.segundo_inimigo = False

        # Carregamento do mapa
        pasta = Path(__file__).resolve().parent / "assets" / "cenario"

        self.fundo = pygame.image.load(
            str(pasta / "mapa_tutorial.png")
        ).convert()

        self.fundo = pygame.transform.scale(
            self.fundo,
            (largura_tela, altura_tela)
        )

        # Carregamento da mascara de colisao desenhada no GIMP
        self.mascara_colisao = pygame.image.load(
            str(pasta / "mascara_tutorial.png")
        ).convert_alpha()

        self.mascara_colisao = pygame.transform.scale(
            self.mascara_colisao,
            (largura_tela, altura_tela)
        )

        # Chao
        self.altura_chao = int(altura_tela * 0.856)

        self.chao = pygame.Rect(
            0, self.altura_chao + 44, largura_tela, 2
        )

        self.plataformas = [self.chao]

        # Jogador
        self.jogador = Jogador(
            80, self.altura_chao - 126 + 44
        )

        # Aumenta a altura do pulo somente no tutorial
        self.jogador.forca_pulo = -21

        # Primeiro inimigo
        self.inimigo = InimigoTerrestre(
            int(largura_tela * 0.75),
            self.altura_chao - 96 + 41
        )

        # Fonte dos textos
        self.fonte = pygame.font.SysFont(
            "arial", 30, bold=True
        )

        self.fonte_final = pygame.font.SysFont(
            "arial", 42, bold=True
        )

        self.fonte_aviso = pygame.font.SysFont(
            "arial", 28, bold=True
        )

    # Recebe os comandos
    def tratar_eventos(self, evento):

        if evento.type == pygame.KEYDOWN:

            if self.concluido:
                return

            if evento.key in (
                pygame.K_w,
                pygame.K_UP
            ):
                self.jogador.pular()

            elif evento.key in (pygame.K_e, pygame.K_SPACE):

                if self.jogador.atacar():
                    self.aplicar_dano()

    # Aplica dano ao inimigo
    def aplicar_dano(self):

        largura_ataque = 80
        altura_ataque = 60

        if self.jogador.direcao == 1:

            area_ataque = pygame.Rect(
                self.jogador.rect.right - 10,
                self.jogador.rect.top + 18,
                largura_ataque,
                altura_ataque
            )

        else:

            area_ataque = pygame.Rect(
                self.jogador.rect.left - largura_ataque + 10,
                self.jogador.rect.top + 18,
                largura_ataque,
                altura_ataque
            )

        if (
            self.inimigo.esta_vivo()
            and area_ataque.colliderect(self.inimigo.rect)
        ):
            self.inimigo.receber_dano(50)

    # Atualiza os elementos
    def atualizar(self):

        if self.concluido:
            return

        teclas = pygame.key.get_pressed()

        self.jogador.atualizar(
            teclas,
            [],
            self.mascara_colisao,
            self.chao
        )

        # Impede o jogador de ultrapassar as laterais
        if self.jogador.rect.left < 0:
            self.jogador.rect.left = 0

        if self.jogador.rect.right > self.largura_tela:
            self.jogador.rect.right = self.largura_tela

        # Atualiza o inimigo
        if self.inimigo.esta_vivo():

            self.inimigo.mover(
                self.largura_tela,
                self.plataformas
            )
            self.inimigo.atacar_jogador(self.jogador)
            self.jogador.vida = self.jogador.vida_maxima

        # Quando o primeiro inimigo morre, aparece o segundo
        elif not self.segundo_inimigo:

            self.segundo_inimigo = True

            self.inimigo = InimigoTerrestre(
                int(self.largura_tela * 0.75),
                self.altura_chao - 96 + 41
            )

        # Quando o segundo inimigo morre, finaliza o tutorial
        elif self.inimigo.morto:

            self.concluido = True

    # Desenha os textos
    def desenhar_texto(self, tela, texto, x, y):

        imagem = self.fonte.render(
            texto, True, (255, 255, 255)
        )

        tela.blit(imagem, (x, y))

    # Desenha o tutorial
    def desenhar(self, tela):

        tela.blit(self.fundo, (0, 0))

        # Instrucoes
        if not self.concluido:

            self.desenhar_texto(
                tela,
                "A / D ou SETAS: MOVIMENTAR",
                30, 30
            )

            self.desenhar_texto(
                tela,
                "W / CIMA : PULAR",
                30, 75
            )

            self.desenhar_texto(
                tela,
                "E / ESPAÇO: ATACAR",
                30, 115
            )
            self.desenhar_texto(
                tela,
                "SHIFT: CORRER",
                30, 155
            )

        # Personagens
        if self.jogador.esta_vivo():
            self.jogador.desenhar(tela)

        self.inimigo.desenhar(tela)

        # Conclusao
        if self.concluido:

            texto_final = self.fonte_final.render(
                "TUTORIAL FINALIZADO",
                True,
                (255, 255, 255)
            )

            texto_aviso = self.fonte_aviso.render(
                "APERTE ESC PARA VOLTAR",
                True,
                (255, 255, 255)
            )

            tela.blit(
                texto_final,
                texto_final.get_rect(
                    center=(
                        self.largura_tela // 2,
                        self.altura_tela // 2 - 30
                    )
                )
            )

            tela.blit(
                texto_aviso,
                texto_aviso.get_rect(
                    center=(
                        self.largura_tela // 2,
                        self.altura_tela // 2 + 35
                    )
                )
            )
