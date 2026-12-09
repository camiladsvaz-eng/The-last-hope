import pygame
import math
from constants import CIANO, AMARELO, VERDE
from utils.colision import verificar_colisao
from pathlib import Path


class Coletavel:
    """Classe-base para todos os objetos coletáveis do jogo."""

    def __init__(
        self,
        x,
        y,
        largura,
        altura,
        tipo,
        fase,
        cor,
        valor=1,
        velocidade_y=0,
        desbloqueado=True,
        caminho_imagem=None,
    ):
        self.tipo = tipo
        self.fase = fase  # "espaco" ou "terrestre"
        self.valor = valor
        self.cor = cor
        self.velocidade_y = velocidade_y
        self.desbloqueado = desbloqueado
        self.coletado = False

        self.y_inicial = y
        self.tempo = 0

        self.rect = pygame.Rect(x, y, largura, altura)
        self.imagem = None

        if caminho_imagem:
            img = pygame.image.load(caminho_imagem).convert_alpha()
            self.imagem = pygame.transform.scale(img, (largura, altura))

    def atualizar(self):
        """Atualiza posição/animação do coletável."""
        if self.coletado:
            return

        if self.velocidade_y != 0:
            self.rect.y += self.velocidade_y
        else:
            self.tempo += 0.08
            self.rect.y = int(self.y_inicial + math.sin(self.tempo) * 4)

    def desenhar(self, tela):
        """Desenha o coletável na tela se ainda não tiver sido coletado."""
        if self.coletado:
            return

        if self.imagem:
            tela.blit(self.imagem, self.rect)
        else:
            pygame.draw.rect(tela, self.cor, self.rect, border_radius=6)

    def verificar_colisao(self, jogador):
        if self.coletado or not self.desbloqueado:
            return False

        if self.tipo == "sobrevivente":
            if self.libertado:
                return False

            area_jogador = jogador.rect.inflate(-30, -30)
            return self.rect.colliderect(area_jogador)

        return verificar_colisao(self, jogador)

    def coletar(self):
        """Marca o objeto como coletado e retorna seu tipo e valor."""
        if not self.coletado and self.desbloqueado:
            self.coletado = True
            return self.tipo, self.valor
        return None, 0


class Cristal(Coletavel):
    """Cristal de energia — coletável exclusivo da fase espacial."""

    def __init__(self, x, y, velocidade_y=0, caminho_imagem=None):
        super().__init__(
            x=x,
            y=y,
            largura=24,
            altura=24,
            tipo="cristal",
            fase="espaco",
            cor=CIANO,
            valor=1,
            velocidade_y=velocidade_y,
            desbloqueado=True,
            caminho_imagem=caminho_imagem,
        )

    def desenhar(self, tela):
        if self.coletado:
            return
        if self.imagem:
            imagem_maior = pygame.transform.scale(
                self.imagem,
                (
                    int(self.imagem.get_width() * 1.5),
                    int(self.imagem.get_height() * 1.5)
                )
            )

            posicao = imagem_maior.get_rect(center=self.rect.center)
            tela.blit(imagem_maior, posicao)

        else:
            cx, cy = self.rect.center
            meio_l = self.rect.width // 2
            meio_a = self.rect.height // 2
            pontos = [
                (cx, cy - meio_a),
                (cx + meio_l, cy),
                (cx, cy + meio_a),
                (cx - meio_l, cy),
            ]
            pygame.draw.polygon(tela, self.cor, pontos)


class PecaTecnologica(Coletavel):
    """Peça tecnológica — coletável exclusivo da fase espacial."""

    def __init__(self, x, y, velocidade_y=0, caminho_imagem=None):
        super().__init__(
            x=x,
            y=y,
            largura=26,
            altura=26,
            tipo="peca_tecnologica",
            fase="espaco",
            cor=AMARELO,
            valor=1,
            velocidade_y=velocidade_y,
            desbloqueado=True,
            caminho_imagem=caminho_imagem,
        )

    def desenhar(self, tela):
        if self.coletado:
            return

        if self.imagem:
            imagem_maior = pygame.transform.scale(
                self.imagem,
                (
                    int(self.imagem.get_width() * 1.5),
                    int(self.imagem.get_height() * 1.5)
                )
            )

            posicao = imagem_maior.get_rect(center=self.rect.center)
            tela.blit(imagem_maior, posicao)
        else:
            super().desenhar(tela)

class FragmentoResgate(Coletavel):
    """Chave usada para liberar os sobreviventes."""

    def __init__(self, x, y, caminho_imagem=None):
        super().__init__(
            x=x,
            y=y,
            largura=26,
            altura=26,
            tipo="fragmento_resgate",
            fase="terrestre",
            cor=AMARELO,
            valor=1,
            velocidade_y=0,
            desbloqueado=True,
            caminho_imagem=None,
        )

        self.carregar_animacao()

        self.quadro_atual = 0
        self.tempo_animacao = pygame.time.get_ticks()
        self.intervalo_animacao = 120

    def carregar_animacao(self):
        caminho = (
            Path(__file__).resolve().parent
            / "assets"
            / "chave.png"
        )

        spritesheet = pygame.image.load(str(caminho)).convert_alpha()

        largura_quadro = spritesheet.get_width() // 8
        altura_quadro = spritesheet.get_height() // 2

        self.animacoes = []

        # Utiliza a primeira linha da spritesheet
        for coluna in range(8):
            quadro = spritesheet.subsurface(
                pygame.Rect(
                    coluna * largura_quadro,
                    0,
                    largura_quadro,
                    altura_quadro
                )
            )

            quadro = pygame.transform.scale(quadro, (40, 40))
            self.animacoes.append(quadro)

    def atualizar(self):
        if self.coletado:
            return

        self.tempo += 0.08
        self.rect.y = int(self.y_inicial + math.sin(self.tempo) * 4)

        tempo_atual = pygame.time.get_ticks()

        if tempo_atual - self.tempo_animacao >= self.intervalo_animacao:
            self.quadro_atual = (self.quadro_atual + 1) % len(self.animacoes)
            self.tempo_animacao = tempo_atual

    def desenhar(self, tela):
        if self.coletado:
            return

        imagem = self.animacoes[self.quadro_atual]

        posicao = (
            self.rect.centerx - 20,
            self.rect.centery - 40
        )

        tela.blit(imagem, posicao)

class Sobrevivente(Coletavel):
    """Sobrevivente da fase terrestre."""

    def __init__(self, x, y, desbloqueado=False, caminho_imagem=None):
        super().__init__(
            x=x,
            y=y,
            largura=24,
            altura=36,
            tipo="sobrevivente",
            fase="terrestre",
            cor=VERDE,
            valor=1,
            velocidade_y=0,
            desbloqueado=desbloqueado,
            caminho_imagem=None,
        )

        self.tempo_fim_animacao = 0
        self.tempo_exibicao_final = 3000

        self.libertado = False
        self.animacao_concluida = False

        self.carregar_animacoes()

        self.linha_animacao = 0
        self.quadro_atual = 0
        self.tempo_animacao = pygame.time.get_ticks()
        self.intervalo_animacao = 120

        self.libertado = False

    def carregar_animacoes(self):
        caminho = (
            Path(__file__).resolve().parent
            / "assets"
            / "sobrevivente.png"
        )

        spritesheet = pygame.image.load(str(caminho)).convert_alpha()

        largura_quadro = spritesheet.get_width() // 8
        altura_quadro = spritesheet.get_height() // 2

        self.animacoes = [[], []]

        for linha in range(2):
            for coluna in range(8):
                quadro = spritesheet.subsurface(
                    pygame.Rect(
                        coluna * largura_quadro,
                        linha * altura_quadro,
                        largura_quadro,
                        altura_quadro
                    )
                )

                quadro = pygame.transform.scale(quadro, (48, 72))
                self.animacoes[linha].append(quadro)

    def desbloquear(self):
        """Permite que o jogador resgate o sobrevivente."""
        self.desbloqueado = True

    def libertar(self):
        if self.desbloqueado and not self.libertado:
            self.libertado = True
            self.linha_animacao = 1
            self.quadro_atual = 0
            self.tempo_animacao = pygame.time.get_ticks()
            self.tempo_fim_animacao = 0
            self.animacao_concluida = False


    def atualizar_animacao(self):
        tempo_atual = pygame.time.get_ticks()

        if self.animacao_concluida:
            return

        if tempo_atual - self.tempo_animacao >= self.intervalo_animacao:

            if self.linha_animacao == 0:
                # Preso: animação contínua
                self.quadro_atual = (self.quadro_atual + 1) % 8

            else:
                # Livre: executa uma vez e permanece no último quadro
                if self.quadro_atual < 7:
                    self.quadro_atual += 1
                else:
                    if self.tempo_fim_animacao == 0:
                        self.tempo_fim_animacao = tempo_atual

                    elif tempo_atual - self.tempo_fim_animacao >= self.tempo_exibicao_final:
                        self.animacao_concluida = True

            self.tempo_animacao = tempo_atual

    def atualizar(self):
        if self.coletado:
            return

        self.atualizar_animacao()

    def desenhar(self, tela):
        if self.coletado:
            return

        imagem = self.animacoes[self.linha_animacao][self.quadro_atual]

        # Mantém os pés do personagem apoiados na posição do coletável.
        posicao = (
            self.rect.centerx - 24,
            self.rect.bottom - 60
        )

        tela.blit(imagem, posicao)

class Planeta1:

    def __init__(self, x, y):
        self.retangulo = pygame.Rect(x, y, 120, 120)

        caminho = (
            Path(__file__).resolve().parent.parent
            / "fase_espacial"
            / "assets"
            / "planeta.png"
        )

        imagem = pygame.image.load(str(caminho)).convert_alpha()

        self.imagem = pygame.transform.scale(
            imagem,
            (120, 120)
        )

        # Configurações da flutuação
        self.y_inicial = y
        self.tempo = 0
        self.amplitude = 4
        self.velocidade_flutuacao = 0.04

    def atualizar(self):
        import math

        self.tempo += self.velocidade_flutuacao

        deslocamento = self.amplitude * math.sin(self.tempo)

        self.retangulo.y = int(self.y_inicial + deslocamento)

    def desenhar(self, tela):
        tela.blit(self.imagem, self.retangulo)