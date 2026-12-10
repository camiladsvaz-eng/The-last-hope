
import pygame
from pathlib import Path

from .nave import Nave
from .inimigos_espaciais import GerenciadorOndas
from sistema_coleta.coletaveis import Planeta1


class FaseEspacial:

    def __init__(self, largura_tela, altura_tela, gerenciador_coletas):

        self.largura_tela = largura_tela
        self.altura_tela = altura_tela

        # Gerenciador compartilhado entre as duas fases
        self.gerenciador_coletas = gerenciador_coletas

        # Plano de fundo
        caminho_fundo = (
            Path(__file__).resolve().parent
            / "assets"
            / "plano_de_fundo_espaço.png"
        )

        self.fundo = pygame.image.load(
            str(caminho_fundo)
        ).convert()

        self.fundo = pygame.transform.scale(
            self.fundo,
            (largura_tela, altura_tela)
        )

        # Nave do jogador
        self.nave = Nave(375, 500)

        # Planeta de destino
        self.planeta = Planeta1(680, 20)

        # Gerenciador dos inimigos e das ondas
        self.gerenciador_ondas = GerenciadorOndas()

        # Energia do jogador
        self.energia_maxima = 100
        self.energia = self.energia_maxima
        pasta_sons = Path(__file__).resolve().parent.parent / "assets" / "sons"
        self.som_dano_nave = pygame.mixer.Sound(str(pasta_sons / "dano_nave.mp3"))

        self.fonte_energia = pygame.font.SysFont(
            "arial", 16, bold=True
        )

        # Controle da transição para a fase terrestre
        self.inicio_transicao = None
        self.transicao_concluida = False


    def iniciar_coletas(self):

        import random

        quantidade = random.randint(3, 5)

        for _ in range(quantidade):
            self.gerenciador_coletas.gerar_coletavel_espacial_aleatorio(
                y_min=-180,
                y_max=80
            )

    def atualizar(self):

        # Atualiza o planeta
        self.planeta.atualizar()

        # Captura as teclas pressionadas
        teclas = pygame.key.get_pressed()

        # Movimento da nave
        self.nave.mover(
            teclas,
            self.largura_tela,
            self.altura_tela
        )

        # Disparo contínuo enquanto SPACE estiver pressionado
        if teclas[pygame.K_SPACE]:
            self.nave.disparar()

        # Atualiza os projéteis da nave
        self.nave.atualizar_projeteis()

        # Atualiza inimigos, chefe e projéteis inimigos
        dano = self.gerenciador_ondas.atualizar(
            self.nave,
            self.nave.projeteis,
            self.gerenciador_coletas
        )

        # Desconta a energia conforme o dano recebido
        if dano > 0:
         self.som_dano_nave.play()
        self.energia -= dano * 5

        # Impede que a energia fique negativa
        self.energia = max(0, self.energia)

        # Atualiza as coletas
        coletados = self.gerenciador_coletas.atualizar(
            self.nave
        )

        # Cristais recuperam 3% da energia
        if "cristal" in coletados:
            self.energia = min(
                self.energia_maxima,
                self.energia + 3
            )

        # Peça tecnológica ativa o power-up
        if "peca_tecnologica" in coletados:
            self.nave.ativar_powerup()

        # Verifica se a nave pode avançar para a fase terrestre
        self.verificar_transicao()

        # Retorna o dano e os itens coletados
        return dano, coletados


    def verificar_transicao(self):

        # Só permite a transição depois da derrota do chefe
        if self.gerenciador_ondas.chefe_derrotado:

            # Verifica colisão entre nave e planeta
            if self.nave.rect.colliderect(self.planeta.retangulo):

                # Inicia o temporizador apenas uma vez
                if self.inicio_transicao is None:
                    self.inicio_transicao = pygame.time.get_ticks()

            # Verifica se o temporizador já foi iniciado
            if self.inicio_transicao is not None:

                tempo_decorrido = (
                    pygame.time.get_ticks() - self.inicio_transicao
                )

                if tempo_decorrido >= 1500:
                    self.transicao_concluida = True


    def desenhar(self, tela):

        # Plano de fundo
        tela.blit(self.fundo, (0, 0))

        # Planeta
        self.planeta.desenhar(tela)

        # Coletáveis e HUD
        self.gerenciador_coletas.desenhar(tela)

        # Nave do jogador
        self.nave.desenhar(tela)
        self.nave.desenhar_projeteis(tela)

        # Inimigos, chefe e projéteis inimigos
        self.gerenciador_ondas.desenhar(tela)

        # Barra de energia
        self.desenhar_barra_energia(tela)


    def desenhar_barra_energia(self, tela):

        # Texto da energia
        texto = self.fonte_energia.render(
            f"ENERGIA: {self.energia}%", True, (255, 255, 255)
        )
        tela.blit(texto, (22, 170))

        # Fundo da barra
        pygame.draw.rect(tela, (70, 70, 70), (22, 195, 200, 20))

        # Preenchimento proporcional à energia
        largura_preenchida = int(
            200 * self.energia / self.energia_maxima
        )

        if self.energia > 60:
            cor = (0, 200, 0)
        elif self.energia > 30:
            cor = (255, 200, 0)
        else:
            cor = (220, 0, 0)

        pygame.draw.rect(
            tela, cor, (22, 195, largura_preenchida, 20)
        )

        # Contorno da barra
        pygame.draw.rect(
            tela, (255, 255, 255), (22, 195, 200, 20), 2
        )