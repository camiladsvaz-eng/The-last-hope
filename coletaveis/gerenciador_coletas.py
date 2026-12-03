import random
import pygame
import constants
from constants import BRANCO, CIANO, AMARELO, VERDE, CINZA_HUD, SCREEN_HEIGHT
from coletaveis.coletaveis import Cristal, PecaTecnologica

CHANCE_DROP_ESPACIAL = getattr(constants, "CHANCE_DROP_ESPACIAL", 0.65)


class GerenciadorColetas:
    """Gerencia os coletáveis da fase atual, drops espaciais e contagem global entre fases."""

    def __init__(self, fase_inicial="espaco", altura_tela=SCREEN_HEIGHT):
        self.fase_atual = fase_inicial
        self.altura_tela = altura_tela
        self.coletaveis = []
        self.contadores = {
            "cristal": 0,
            "peca_tecnologica": 0,
            "sobrevivente": 0,
        }
        self.fonte = pygame.font.SysFont("arial", 20, bold=True)

    def definir_fase(self, nova_fase):
        """Troca a fase atual e limpa os itens da fase anterior, preservando os contadores."""
        self.fase_atual = nova_fase
        self.coletaveis.clear()

    def adicionar_coletavel(self, coletavel):
        """Adiciona o coletável apenas se ele pertencer à fase atual."""
        if coletavel.fase != self.fase_atual:
            return False
        self.coletaveis.append(coletavel)
        return True

    def gerar_drop_espacial(self, x, y, chance=CHANCE_DROP_ESPACIAL):
        """Gera um Cristal ou PecaTecnologica onde um inimigo espacial foi destruído."""
        if self.fase_atual != "espaco":
            return

        if random.random() <= chance:
            if random.random() < 0.65:
                self.adicionar_coletavel(Cristal(x, y, velocidade_y=2.2))
            else:
                self.adicionar_coletavel(PecaTecnologica(x, y, velocidade_y=2.2))

    def gerar_drop_chefe(self, x, y):
        """Solta uma recompensa de cristais e peças ao derrotar o chefe espacial."""
        if self.fase_atual != "espaco":
            return

        for offset_x in (-60, -20, 20, 60):
            self.adicionar_coletavel(Cristal(x + offset_x, y, velocidade_y=2.0))
        for offset_x in (-40, 40):
            self.adicionar_coletavel(
                PecaTecnologica(x + offset_x, y - 24, velocidade_y=2.0)
            )

    def desbloquear_sobreviventes(self):
        """Libera o resgate dos sobreviventes quando os inimigos do planeta forem eliminados."""
        for item in self.coletaveis:
            if item.tipo == "sobrevivente":
                item.desbloquear()

    def todos_sobreviventes_coletados(self):
        """Retorna True se não restar nenhum sobrevivente pendente na fase terrestre."""
        return not any(item.tipo == "sobrevivente" for item in self.coletaveis)

    def resetar_tudo(self):
        """Zera coletáveis e contadores (útil ao reiniciar o jogo)."""
        self.coletaveis.clear()
        for chave in self.contadores:
            self.contadores[chave] = 0

    def atualizar(self, jogador):
        """Atualiza coletáveis, remove os que saíram da tela e contabiliza colisões."""
        for item in self.coletaveis[:]:
            item.atualizar()

            if item.rect.top > self.altura_tela:
                self.coletaveis.remove(item)
                continue

            if item.verificar_colisao(jogador):
                tipo, valor = item.coletar()
                if tipo in self.contadores:
                    self.contadores[tipo] += valor
                self.coletaveis.remove(item)

    def desenhar(self, tela, hud_x=10, hud_y=10):
        """Desenha todos os coletáveis ativos e o painel de contadores."""
        for item in self.coletaveis:
            item.desenhar(tela)
        self.desenhar_interface(tela, x=hud_x, y=hud_y)

    def desenhar_interface(self, tela, x=10, y=10):
        """Exibe os contadores individuais e a fase atual em posição configurável."""
        painel = pygame.Rect(x, y, 240, 120)
        pygame.draw.rect(tela, CINZA_HUD, painel, border_radius=8)
        pygame.draw.rect(tela, BRANCO, painel, 2, border_radius=8)

        titulo_fase = "Fase: Espaço" if self.fase_atual == "espaco" else "Fase: Planeta"
        itens_hud = [
            (titulo_fase, BRANCO, y + 8),
            (f"Cristais: {self.contadores['cristal']}", CIANO, y + 34),
            (f"Peças Tech: {self.contadores['peca_tecnologica']}", AMARELO, y + 60),
            (f"Sobreviventes: {self.contadores['sobrevivente']}", VERDE, y + 86),
        ]

        for texto, cor, pos_y in itens_hud:
            superficie_texto = self.fonte.render(texto, True, cor)
            tela.blit(superficie_texto, (x + 12, pos_y))

    def obter_contagem(self, tipo):
        """Retorna a quantidade atual coletada de um tipo específico."""
        return self.contadores.get(tipo, 0)