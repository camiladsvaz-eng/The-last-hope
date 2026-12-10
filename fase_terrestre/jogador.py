
import pygame
from pathlib import Path
from .personagem import Personagem


class Jogador(Personagem):
    def __init__(self, x, y):
        super().__init__(x, y, 126, 126, 5, 100)

        # Velocidade de corrida
        self.velocidade_corrida = 8

        # Estado do ataque
        self.atacando = False
        pasta_sons = Path(__file__).resolve().parent.parent / "assets" / "sons"
        self.som_espada = pygame.mixer.Sound(str(pasta_sons / "espada.mp3"))
        pasta_sons = Path(__file__).resolve().parent.parent / "assets" / "sons"
        self.som_pulo = pygame.mixer.Sound(str(pasta_sons / "pulo.mp3"))
        pasta_sons = Path(__file__).resolve().parent.parent / "assets" / "sons"
        self.som_dano = pygame.mixer.Sound(str(pasta_sons / "dano_jogador.mp3"))

        # Localizacao das imagens
        pasta_imagens = Path(__file__).resolve().parent / "assets" / "jogador"

        # Carregamento das animacoes
        self.carregar_animacao(
            "idle",
            str(pasta_imagens / "Swordsman_lvl3_Idle_with_shadow.png"),
            64, 64, linha=0
        )

        self.carregar_animacao(
            "walk",
            str(pasta_imagens / "Swordsman_lvl3_Walk_with_shadow.png"),
            64, 64, linha=0
        )

        self.carregar_animacao(
            "run",
            str(pasta_imagens / "Swordsman_lvl3_Run_with_shadow.png"),
            64, 64, linha=0
        )

        self.carregar_animacao(
            "attack",
            str(pasta_imagens / "Swordsman_lvl3_attack_with_shadow.png"),
            64, 64, linha=0
        )

        self.definir_animacao("idle")

    # Comando de ataque
    def atacar(self):
        if not self.atacando and self.esta_vivo():
            self.atacando = True
            self.som_espada.play()
            self.definir_animacao("attack", loop=False)
            return True

        return False
    
    # Som dano recebido
    def receber_dano(self, dano):
        super().receber_dano(dano)
        self.som_dano.play()

    # Comando de pulo
    def pular(self):
        if self.no_chao:
            super().pular()
            self.som_pulo.play()

    # Colisao exclusiva do jogador com a mascara
    def aplicar_gravidade_mascara(self, mascara, chao):
        margem_lateral = 45
        margem_inferior = 44

        posicao_anterior = self.rect.copy()

        self.velocidade_y += self.gravidade
        self.rect.y += round(self.velocidade_y)

        self.no_chao = False

        # Colisao com o chao
        if self.velocidade_y >= 0:
            if (
                posicao_anterior.bottom <= chao.top
                and self.rect.bottom >= chao.top
            ):
                self.rect.bottom = chao.top
                self.velocidade_y = 0
                self.no_chao = True

        # Colisao com as plataformas
        if self.velocidade_y >= 0:
            inicio_y = max(
                0,
                posicao_anterior.bottom - margem_inferior
            )

            fim_y = min(
                mascara.get_height() - 1,
                self.rect.bottom - margem_inferior
            )

            inicio_x = max(0, self.rect.left + margem_lateral)
            fim_x = min(
                mascara.get_width(),
                self.rect.right - margem_lateral
            )

            for y in range(inicio_y, fim_y + 1):
                encontrou = False

                for x in range(inicio_x, fim_x):
                    if mascara.get_at((x, y)).a > 0:
                        encontrou = True
                        break

                if encontrou:
                    self.rect.bottom = y + margem_inferior
                    self.velocidade_y = 0
                    self.no_chao = True
                    break

    # Atualizacao do jogador
    def atualizar(self, teclas, plataformas, mascara_colisao, chao):
        if not self.esta_vivo():
            return

        direcao = 0

        # Movimentacao
        if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
            direcao = -1

        if teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
            direcao = 1

        # Corrida com Shift
        if teclas[pygame.K_LSHIFT] or teclas[pygame.K_RSHIFT]:
            self.velocidade = self.velocidade_corrida
        else:
            self.velocidade = 5

        # Movimento e gravidade
        self.mover_horizontal(direcao, plataformas)
        self.aplicar_gravidade_mascara(mascara_colisao, chao)

        # Escolha da animacao
        if not self.atacando:
            if direcao != 0:
                if self.velocidade == self.velocidade_corrida:
                    self.definir_animacao("run")
                else:
                    self.definir_animacao("walk")
            else:
                self.definir_animacao("idle")

        # Atualizacao da animacao
        self.atualizar_animacao()

        # Finalizacao do ataque
        if self.atacando and self.animacao_finalizada:
            self.atacando = False
            self.definir_animacao("idle")
