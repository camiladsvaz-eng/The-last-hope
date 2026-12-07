import pygame
import random
from pathlib import Path
from .jogador import Jogador
from .gerenciador_inimigos import GerenciadorInimigos
from .inimigos_terrestres import InimigoTerrestre
from sistema_coleta.coletaveis import Sobrevivente


class FaseTerrestre:
    def __init__(self, largura_tela, altura_tela, gerenciador_coletas):
        self.largura_tela = largura_tela
        self.altura_tela = altura_tela
        self.gerenciador_coletas = gerenciador_coletas

        # Carregamento do cenário
        pasta_imagens = Path(__file__).resolve().parent / "assets" / "cenario"

        self.fundo = pygame.image.load(
            str(pasta_imagens / "planeta.png")
        ).convert()

        self.fundo = pygame.transform.scale(
            self.fundo,
            (largura_tela, altura_tela)
        )

        # Definição da altura do chão
        altura_chao = int(altura_tela * 0.929)

        self.altura_chao = altura_chao

         # Carregamento da máscara de colisão
        self.mascara_colisao = pygame.image.load(
            str(pasta_imagens / "mascara_colisao.png")
        ).convert_alpha()

        self.mascara_colisao = pygame.transform.scale(
            self.mascara_colisao,
            (largura_tela, altura_tela)
        )

        self.chao = pygame.Rect(
            0,
            altura_chao,
            largura_tela,
            2
        )
        # Lista de colisões físicas dos inimigos e movimentação
        self.plataformas = [self.chao]

        # Criação do jogador
        self.jogador = Jogador(
            80,
            altura_chao - 126
        )
        self.fonte_vida = pygame.font.Font(None, 30)

        # Criação do gerenciador de inimigos
        self.gerenciador_inimigos = GerenciadorInimigos()
        self.sobreviventes_desbloqueados = False

        # Sistema de aparecimento aleatório
        self.total_inimigos = 6
        self.inimigos_criados = 0

        self.max_inimigos_vivos = 3

        self.proximo_spawn = pygame.time.get_ticks() + 500

        # Criação dos sobreviventes
        sobrevivente1 = Sobrevivente(
            450,
            altura_chao - 36
        )

        sobrevivente2 = Sobrevivente(
            750,
            altura_chao - 36
        )

        self.gerenciador_coletas.adicionar_coletavel(sobrevivente1)
        self.gerenciador_coletas.adicionar_coletavel(sobrevivente2)

    # Recebe os comandos do teclado
    def tratar_eventos(self, evento):
        if evento.type == pygame.KEYDOWN:

            if evento.key == pygame.K_SPACE:
                self.jogador.pular()

            elif evento.key == pygame.K_RETURN:
                if self.jogador.atacar():
                    self.aplicar_dano_inimigos()

    def aplicar_dano_inimigos(self):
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

        for inimigo in self.gerenciador_inimigos.inimigos:
            if inimigo.esta_vivo() and area_ataque.colliderect(inimigo.rect):
                inimigo.receber_dano(50)
                print("Inimigo recebeu dano! Vida:", inimigo.vida)

    # Atualiza os elementos da fase
    def atualizar(self):
        if not self.jogador.esta_vivo():
            return

        teclas = pygame.key.get_pressed()

        self.jogador.atualizar(
            teclas,
            self.plataformas,
            self.mascara_colisao,
            self.chao
        )
        # Impede o jogador de sair pelas laterais da tela
        if self.jogador.rect.left < -45:
            self.jogador.rect.left = -45

        if self.jogador.rect.right > self.largura_tela + 45:
            self.jogador.rect.right = self.largura_tela + 45

        self.gerenciador_inimigos.atualizar(
            self.largura_tela,
            self.plataformas
        )

        for inimigo in self.gerenciador_inimigos.inimigos:
            if inimigo.esta_vivo():
                inimigo.atacar_jogador(self.jogador)

        if (
            self.inimigos_criados >= self.total_inimigos
            and self.gerenciador_inimigos.todos_derrotados()
            and not self.sobreviventes_desbloqueados
        ):
            self.gerenciador_coletas.desbloquear_sobreviventes()
            self.sobreviventes_desbloqueados = True

        tempo_atual = pygame.time.get_ticks()

        inimigos_vivos = sum(
            1 for inimigo in self.gerenciador_inimigos.inimigos
            if inimigo.esta_vivo()
        )

        if (
            self.inimigos_criados < self.total_inimigos
            and inimigos_vivos < self.max_inimigos_vivos
            and tempo_atual >= self.proximo_spawn
        ):
            self.spawn_inimigo()

            intervalo = max(
                1500,
                4500 - (self.inimigos_criados // 2) * 500
            )

            self.proximo_spawn = (
                pygame.time.get_ticks() + random.randint(1000, intervalo)
            )
            
    # Desenha o cenário
    def desenhar(self, tela):
        tela.blit(self.fundo, (0, 0))

        # Desenho do jogador
        if self.jogador.esta_vivo():
            self.jogador.desenhar(tela)

        self.gerenciador_inimigos.desenhar(tela)

        # Barra de vida
        largura_barra = 200
        altura_barra = 22

        pygame.draw.rect(
            tela,
            (60, 0, 0),
            (20, 20, largura_barra, altura_barra)
        )

        largura_vida = int(
            largura_barra * self.jogador.vida / self.jogador.vida_maxima
        )

        if largura_vida > 0:
            pygame.draw.rect(
                tela,
                (30, 220, 60),
                (20, 20, largura_vida, altura_barra)
            )

        pygame.draw.rect(
            tela,
            (255, 255, 255),
            (20, 20, largura_barra, altura_barra),
            2
        )

        texto_vida = self.fonte_vida.render(
            f"Vida: {self.jogador.vida}/{self.jogador.vida_maxima}",
            True,
            (255, 255, 255)
        )

        tela.blit(texto_vida, (20, 48))

    def spawn_inimigo(self):

        # Conta apenas os inimigos ainda vivos
        vivos = sum(
            1 for inimigo in self.gerenciador_inimigos.inimigos
            if inimigo.esta_vivo()
        )

        if vivos >= self.max_inimigos_vivos:
            return

        if self.inimigos_criados >= self.total_inimigos:
            return

        # Posição aleatória
        for tentativa in range(30):
            x = random.randint(40, self.largura_tela - 136)

            if abs(x - self.jogador.rect.x) >= 250:
                break
        else:
            # Se não encontrar uma posição distante, usa o lado oposto
            if self.jogador.rect.centerx < self.largura_tela // 2:
                x = self.largura_tela - 136
            else:
                x = 40

        y = self.altura_chao - 96

        inimigo = InimigoTerrestre(x, y)

        self.gerenciador_inimigos.adicionar_inimigo(inimigo)

        self.inimigos_criados += 1

        print("Novo inimigo apareceu!")