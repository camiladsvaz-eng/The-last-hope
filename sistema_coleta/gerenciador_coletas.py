import random
import pygame
from constants import (
    BRANCO,
    CIANO,
    AMARELO,
    VERDE,
    CINZA_HUD,
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
)
from sistema_coleta.coletaveis import Cristal, PecaTecnologica
from pathlib import Path

class GerenciadorColetas:
    """Gerencia os coletáveis da fase atual e preserva a contagem global entre fases."""

    def __init__(
        self,
        fase_inicial="espaco",
        altura_tela=SCREEN_HEIGHT,
        largura_tela=SCREEN_WIDTH,
    ):
        self.fase_atual = fase_inicial
        self.altura_tela = altura_tela
        self.largura_tela = largura_tela
        self.coletaveis = []
        self.contadores = {
            "cristal": 0,
            "peca_tecnologica": 0,
            "fragmento_resgate": 0,
            "sobrevivente": 0,
        }
        self.fonte = pygame.font.SysFont("arial", 20, bold=True)
        pasta_sons = Path(__file__).resolve().parent.parent / "assets" / "sons"
        self.som_coleta = pygame.mixer.Sound(str(pasta_sons / "coletaveis.mp3"))

        # Caminho das imagens dos coletáveis espaciais
        self.diretorio_assets = (
            Path(__file__).resolve().parent.parent
            / "fase_espacial"
            / "assets")

        # Controle do spawn aleatório contínuo na fase espacial
        self.max_coletaveis_espaco = 5
        self.proximo_spawn_espacial = (
            pygame.time.get_ticks() + random.randint(2000, 4000)
        )

    def definir_fase(self, nova_fase):
        """Troca a fase atual e limpa os itens da fase anterior, preservando os contadores."""
        self.fase_atual = nova_fase
        self.coletaveis.clear()
        self.proximo_spawn_espacial = (
            pygame.time.get_ticks() + random.randint(2000, 4000)
        )

    def adicionar_coletavel(self, coletavel):
        """Adiciona o coletável apenas se ele pertencer à fase atual."""
        if coletavel.fase != self.fase_atual:
            return False
        self.coletaveis.append(coletavel)
        return True

    def gerar_coletavel_espacial_aleatorio(self, y_min=-80, y_max=-30):
        """Cria um Cristal (65%) ou Peça Tecnológica (35%) em posição e velocidade aleatórias."""
        if self.fase_atual != "espaco":
            return False

        x = random.randint(60, self.largura_tela - 60)
        y = random.randint(y_min, y_max)
        velocidade_y = random.randint(2, 4)

        if random.random() < 0.65:
            coletavel = Cristal(
                x,
                y,
                velocidade_y=velocidade_y,
                caminho_imagem=str(self.diretorio_assets / "cristal.png"))
        
        else:
            coletavel = PecaTecnologica(
                x,
                y,
                velocidade_y=velocidade_y,
                caminho_imagem=str(self.diretorio_assets / "peça_tech.png"))

        return self.adicionar_coletavel(coletavel)

    def _gerar_drop(self, x, y):
        """Gera um cristal ou uma peça tecnológica na posição informada."""

        velocidade_y = random.randint(2, 4)

        if random.random() < 0.65:
            coletavel = Cristal(
                x,
                y,
                velocidade_y=velocidade_y,
                caminho_imagem=str(
                    self.diretorio_assets / "cristal.png"
                )
            )
        else:
            coletavel = PecaTecnologica(
                x,
                y,
                velocidade_y=velocidade_y,
                caminho_imagem=str(
                    self.diretorio_assets / "peça_tech.png"
                )
            )

        return self.adicionar_coletavel(coletavel)

    def atualizar_spawn_espacial(self):
        """Gera coletáveis espaciais em intervalos aleatórios durante a fase espacial."""
        if self.fase_atual != "espaco":
            return

        tempo_atual = pygame.time.get_ticks()
        if tempo_atual >= self.proximo_spawn_espacial:
            if len(self.coletaveis) < self.max_coletaveis_espaco:
                self.gerar_coletavel_espacial_aleatorio()
            self.proximo_spawn_espacial = tempo_atual + random.randint(2500, 5000)

    def desbloquear_sobreviventes(self):
        quantidade_fragmentos = self.contadores["fragmento_resgate"]
        quantidade_resgatados = self.contadores["sobrevivente"]

        quantidade_disponivel = quantidade_fragmentos - quantidade_resgatados

        for coletavel in self.coletaveis:
            if coletavel.tipo == "sobrevivente":
                coletavel.desbloqueado = quantidade_disponivel > 0

    def resetar_tudo(self):
        """Zera coletáveis e contadores (útil ao reiniciar o jogo)."""
        self.coletaveis.clear()
        for chave in self.contadores:
            self.contadores[chave] = 0
        self.proximo_spawn_espacial = (
            pygame.time.get_ticks() + random.randint(2000, 4000)
        )

    def atualizar(self, jogador):
        """Atualiza coletáveis, controla spawn espacial e contabiliza colisões."""
        self.atualizar_spawn_espacial()

        coletas_realizadas = []

        for item in self.coletaveis[:]:
            item.atualizar()

            # Remove o sobrevivente somente após terminar a animação.
            if item.tipo == "sobrevivente" and item.libertado:
                if item.animacao_concluida:
                    item.coletado = True
                    self.coletaveis.remove(item)

                continue

            if item.rect.top > self.altura_tela:
                self.coletaveis.remove(item)
                continue

            if item.verificar_colisao(jogador):

                self.som_coleta.play()

                if item.tipo == "sobrevivente":
                    item.libertar()

                    self.contadores["sobrevivente"] += 1

                    self.desbloquear_sobreviventes()

                    print("Sobrevivente resgatado!")

                    coletas_realizadas.append("sobrevivente")

                else:
                    tipo, valor = item.coletar()

                    if tipo in self.contadores:
                        self.contadores[tipo] += valor

                    self.coletaveis.remove(item)

                    if tipo == "fragmento_resgate":
                        self.desbloquear_sobreviventes()
                        print("Chave coletada!")

                    coletas_realizadas.append(tipo)

        return coletas_realizadas

    def desenhar(self, tela):
        """Desenha todos os coletáveis ativos e o painel de contadores."""
        for item in self.coletaveis:
            item.desenhar(tela)
        self.desenhar_interface(tela)

    def desenhar_interface(self, tela):
        """Exibe os contadores da fase atual."""

        painel = pygame.Rect(10, 10, 260, 145)

        titulo_fase = (
            "Fase: Espaço"
            if self.fase_atual == "espaco"
            else "Fase: Planeta"
        )

        itens_hud = [
            (titulo_fase, BRANCO, 18),
            (f"Cristais: {self.contadores['cristal']}", CIANO, 44),
            (f"Peças Tech: {self.contadores['peca_tecnologica']}", AMARELO, 70),
            (f"Chaves: {self.contadores['fragmento_resgate']}/2", AMARELO, 96),
            (f"Sobreviventes: {self.contadores['sobrevivente']}", VERDE, 122),
        ]

        pygame.draw.rect(tela, CINZA_HUD, painel, border_radius=8)
        pygame.draw.rect(tela, BRANCO, painel, 2, border_radius=8)

        for texto, cor, y in itens_hud:
            superficie_texto = self.fonte.render(texto, True, cor)
            tela.blit(superficie_texto, (22, y))

    def obter_contagem(self, tipo):
        """Retorna a quantidade atual coletada de um tipo específico."""
        return self.contadores.get(tipo, 0)