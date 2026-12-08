import pygame
from constants import BRANCO, CIANO, AMARELO, VERDE, CINZA_HUD, SCREEN_HEIGHT


class GerenciadorColetas:
    """Gerencia os coletáveis da fase atual e preserva a contagem global entre fases."""

    def __init__(self, fase_inicial="espaco", altura_tela=SCREEN_HEIGHT):
        self.fase_atual = fase_inicial
        self.altura_tela = altura_tela
        self.coletaveis = []
        self.contadores = {
            "cristal": 0,
            "peca_tecnologica": 0,
            "fragmento_resgate": 0,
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

    
    def atualizar(self, jogador):
        """Atualiza coletáveis e contabiliza colisões."""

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