import random
import pygame
import constants
from utils.colision import verificar_colisao

SCREEN_WIDTH = getattr(constants, "SCREEN_WIDTH", 1100)
SCREEN_HEIGHT = getattr(constants, "SCREEN_HEIGHT", 750)
BRANCO = getattr(constants, "BRANCO", (255, 255, 255))
VERMELHO = getattr(constants, "VERMELHO", (220, 60, 60))
AMARELO = getattr(constants, "AMARELO", (255, 200, 0))
ROXO = getattr(constants, "ROXO", (160, 60, 220))
LARANJA = getattr(constants, "LARANJA", (255, 120, 40))
MAGENTA = getattr(constants, "MAGENTA", (220, 40, 120))
CINZA_ESCURO = getattr(constants, "CINZA_ESCURO", (60, 60, 75))
TOTAL_ONDAS = getattr(constants, "TOTAL_ONDAS", 3)
VIDA_CHEFE = getattr(constants, "VIDA_CHEFE", 28)


class ProjetilInimigo:
    imagem = None

    """Projétil disparado pelas naves inimigas e pelo chefe espacial."""

    def __init__(self, x, y, velocidade_x=0.0, velocidade_y=6.0, dano=1):
        self.pos_x = float(x - 4)
        self.pos_y = float(y)
        self.rect = pygame.Rect(int(self.pos_x), int(self.pos_y), 8, 16)
        self.velocidade_x = float(velocidade_x)
        self.velocidade_y = float(velocidade_y)
        self.dano = dano

    def atualizar(self):
        self.pos_x += self.velocidade_x
        self.pos_y += self.velocidade_y
        self.rect.x = int(self.pos_x)
        self.rect.y = int(self.pos_y)

    def fora_da_tela(self):
        return (
            self.rect.top > SCREEN_HEIGHT
            or self.rect.right < 0
            or self.rect.left > SCREEN_WIDTH)

    def desenhar(self, tela):
        if ProjetilInimigo.imagem is not None:
            posicao = ProjetilInimigo.imagem.get_rect(
                center=self.rect.center
            )
            tela.blit(ProjetilInimigo.imagem, posicao)
        else:
            pygame.draw.rect(tela, LARANJA, self.rect, border_radius=3)

class NaveInimiga:
    """Nave inimiga comum da fase espacial."""

    def __init__(
        self,
        x,
        y,
        largura=80,
        altura=70,
        vida=2,
        velocidade_x=2.2,
        velocidade_y=1.2,
        cadencia_tiro=95,
        cor=ROXO,
        caminho_imagem=None,
    ):
        self.pos_x = float(x)
        self.pos_y = float(y)
        self.rect = pygame.Rect(int(x), int(y), largura, altura)
        self.vida_maxima = vida
        self.vida = vida
        self.velocidade_x = float(velocidade_x)
        self.velocidade_y = float(velocidade_y)
        self.cadencia_tiro = cadencia_tiro
        self.contador_tiro = random.randint(25, cadencia_tiro)
        self.tempo_flash_dano = 0
        self.cor = cor
        self.imagem = None

        if caminho_imagem:
            img = pygame.image.load(caminho_imagem).convert_alpha()

            self.imagem = pygame.transform.scale(
                img,
                (largura + 20, altura + 10))

    def atualizar(self, lista_projeteis):
        """Move a nave em zigue-zague e dispara apenas quando est├í vis├¡vel na tela."""
        self.pos_x += self.velocidade_x
        self.pos_y += self.velocidade_y
        self.rect.x = int(self.pos_x)
        self.rect.y = int(self.pos_y)

        if self.rect.left <= 0:
            self.rect.left = 0
            self.pos_x = float(self.rect.x)
            self.velocidade_x = abs(self.velocidade_x)
        elif self.rect.right >= SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
            self.pos_x = float(self.rect.x)
            self.velocidade_x = -abs(self.velocidade_x)

        if self.tempo_flash_dano > 0:
            self.tempo_flash_dano -= 1

        if self.rect.top >= 0:
            self.contador_tiro -= 1
            if self.contador_tiro <= 0:
                self.atirar(lista_projeteis)
                self.contador_tiro = self.cadencia_tiro

    def atirar(self, lista_projeteis):
        tiro = ProjetilInimigo(self.rect.centerx, self.rect.bottom, velocidade_y=5.8)
        lista_projeteis.append(tiro)

    def receber_dano(self, dano=1):
        """Aplica dano e retorna True se a nave foi destru├¡da."""
        self.vida -= dano
        self.tempo_flash_dano = 6
        return self.vida <= 0

    def desenhar(self, tela):
        if self.imagem:
            posicao = self.imagem.get_rect(center=self.rect.center)
            tela.blit(self.imagem, posicao)
        else:
            cor_atual = BRANCO if self.tempo_flash_dano > 0 else self.cor
            pontos = [
                (self.rect.left, self.rect.top),
                (self.rect.right, self.rect.top),
                (self.rect.centerx, self.rect.bottom),
            ]
            pygame.draw.polygon(tela, cor_atual, pontos)


class ChefeEspacial(NaveInimiga):
    """Chefe espacial com entrada invulnerável, barra de vida e modo fúria."""

    def __init__(self, caminho_imagem=None):
        largura = 300
        altura = 160

        super().__init__(
            x=(SCREEN_WIDTH - largura) // 2,
            y=-altura,
            largura=largura,
            altura=altura,
            vida=VIDA_CHEFE,
            velocidade_x=3.6,
            velocidade_y=2.2,
            cadencia_tiro=56,
            cor=MAGENTA,
            caminho_imagem=caminho_imagem,)

        if self.imagem is not None:
            self.imagem = pygame.transform.scale(
                self.imagem,
                (largura, altura))

        # Retângulo de colisão menor que a imagem
        self.rect_colisao = pygame.Rect(
            self.rect.x + 25,
            self.rect.y + 15,
            self.rect.width - 50,
            self.rect.height - 30
        )

        self.y_alvo = 70
        self.entrando = True
        self.modo_furia = False
        self.fonte_barra = pygame.font.SysFont("arial", 14, bold=True)

    def atualizar(self, lista_projeteis):
        if self.tempo_flash_dano > 0:
            self.tempo_flash_dano -= 1

        if self.entrando:
            self.pos_y += self.velocidade_y
            self.rect.y = int(self.pos_y)
            self.rect_colisao.center = self.rect.center
            if self.rect.y >= self.y_alvo:
                self.rect.y = self.y_alvo
                self.pos_y = float(self.y_alvo)
                self.entrando = False
            return

        # Ativa modo fúria ao atingir metade da vida
        if not self.modo_furia and self.vida <= self.vida_maxima // 2:
            self.modo_furia = True
            self.velocidade_x = 5.4 if self.velocidade_x > 0 else -5.4
            self.cadencia_tiro = 40

        self.pos_x += self.velocidade_x
        self.rect.x = int(self.pos_x)
        self.rect_colisao.center = self.rect.center

        if self.rect.left <= 20:
            self.rect.left = 20
            self.pos_x = float(self.rect.x)
            self.velocidade_x = abs(self.velocidade_x)
        elif self.rect.right >= SCREEN_WIDTH - 20:
            self.rect.right = SCREEN_WIDTH - 20
            self.pos_x = float(self.rect.x)
            self.velocidade_x = -abs(self.velocidade_x)

        self.rect_colisao.center = self.rect.center
        self.contador_tiro -= 1
        if self.contador_tiro <= 0:
            self.atirar(lista_projeteis)
            self.contador_tiro = self.cadencia_tiro

    def receber_dano(self, dano=1):
        """Não recebe dano enquanto ainda está entrando na tela."""
        if self.entrando:
            return False
        return super().receber_dano(dano)

    def atirar(self, lista_projeteis):
        """Dispara 3 projéteis em leque (ou 5 no modo fúria)."""
        cx = self.rect.centerx
        cy = self.rect.bottom

        if self.modo_furia:
            rajada = [
                (-3.2, 5.4, -40),
                (-1.6, 6.0, -20),
                (0.0, 6.6, 0),
                (1.6, 6.0, 20),
                (3.2, 5.4, 40),
            ]
        else:
            rajada = [
                (-2.2, 5.4, -28),
                (0.0, 6.2, 0),
                (2.2, 5.4, 28),
            ]

        for vx, vy, offset_x in rajada:
            lista_projeteis.append(
                ProjetilInimigo(cx + offset_x, cy, velocidade_x=vx, velocidade_y=vy)
            )

    def desenhar(self, tela):
        if self.imagem:
            tela.blit(self.imagem, self.rect)
        else:
            cor_atual = BRANCO if self.tempo_flash_dano > 0 else self.cor
            cor_borda = AMARELO if self.modo_furia else BRANCO
            pygame.draw.rect(tela, cor_atual, self.rect, border_radius=12)
            pygame.draw.rect(
                tela, cor_borda, self.rect, 3 if self.modo_furia else 2, border_radius=12
            )

        self.desenhar_barra_vida(tela)

    def desenhar_barra_vida(self, tela):
        largura_barra = self.rect.width
        altura_barra = 10
        x = self.rect.left
        y = self.rect.top - 16

        proporcao = max(0.0, self.vida / self.vida_maxima)
        fundo = pygame.Rect(x, y, largura_barra, altura_barra)
        preenchimento = pygame.Rect(x, y, int(largura_barra * proporcao), altura_barra)

        cor_barra = AMARELO if self.modo_furia else VERMELHO
        pygame.draw.rect(tela, CINZA_ESCURO, fundo, border_radius=4)
        pygame.draw.rect(tela, cor_barra, preenchimento, border_radius=4)
        pygame.draw.rect(tela, BRANCO, fundo, 1, border_radius=4)

        rotulo = "CHEFE (FÚRIA)" if self.modo_furia else "CHEFE ESPACIAL"
        texto = self.fonte_barra.render(rotulo, True, BRANCO)
        tela.blit(texto, (self.rect.centerx - texto.get_width() // 2, y - 18))


class GerenciadorOndas:
    """Gerencia ondas progressivas, chefe espacial, proj├®teis inimigos e drops."""

    def __init__(self, total_ondas=TOTAL_ONDAS):
        self.total_ondas = total_ondas
        self.fonte_hud = pygame.font.SysFont("arial", 20, bold=True)
        self.fonte_aviso = pygame.font.SysFont("arial", 36, bold=True)
        
        # Carrega a imagem do laser vermelho dos inimigos
        ProjetilInimigo.imagem = pygame.image.load(
            "fase_espacial/assets/lazer_vermelho.png"
        ).convert_alpha()

        ProjetilInimigo.imagem = pygame.transform.scale(
            ProjetilInimigo.imagem,
            (8, 24))
        
        self.resetar()

    def resetar(self):
        """Reinicia o estado das ondas para uma nova partida."""
        self.onda_atual = 0
        self.inimigos = []
        self.projeteis_inimigos = []
        self.chefe = None
        self.chefe_derrotado = False
        self.tempo_transicao = 0
        self.mensagem_aviso = ""
        self.cooldown_colisao_chefe = 0
        self._agendar_proxima_onda()

    def _agendar_proxima_onda(self):
        self.onda_atual += 1
        self.tempo_transicao = 90  # 1,5s a 60 FPS

        if self.onda_atual <= self.total_ondas:
            self.mensagem_aviso = f"ONDA {self.onda_atual}"
        else:
            self.mensagem_aviso = "ALERTA: CHEFE ESPACIAL!"

    def _gerar_onda_atual(self):
        if self.onda_atual <= self.total_ondas:
            config_ondas = {
                1: {"qtd": 6, "vida": 2, "vel_x": 2.2, "vel_y": 1.1, "cadencia": 110},
                2: {"qtd": 8, "vida": 2, "vel_x": 2.8, "vel_y": 1.35, "cadencia": 88},
                3: {"qtd": 10, "vida": 3, "vel_x": 3.5, "vel_y": 1.6, "cadencia": 72},
            }
            cfg = config_ondas.get(self.onda_atual, config_ondas[3])

            for _ in range(cfg["qtd"]):
                x = random.randint(40, SCREEN_WIDTH - 90)
                y = random.randint(-340, -45)
                direcao = random.choice([-1, 1])
                self.inimigos.append(
                    NaveInimiga(
                        x=x,
                        y=y,
                        vida=cfg["vida"],
                        velocidade_x=cfg["vel_x"] * direcao,
                        velocidade_y=cfg["vel_y"],
                        cadencia_tiro=cfg["cadencia"],
                        caminho_imagem="fase_espacial/assets/nave_inimiga.teste.png"
                    )
                )
        elif self.chefe is None and not self.chefe_derrotado:
            self.chefe = ChefeEspacial(caminho_imagem="fase_espacial/assets/chefe_final.espaço.png")

    def pular_para_chefe(self):
        """Atalho ├║til para testes: limpa inimigos atuais e invoca o chefe."""
        self.inimigos.clear()
        self.projeteis_inimigos.clear()
        self.onda_atual = self.total_ondas
        self.chefe = None
        self.chefe_derrotado = False
        self._agendar_proxima_onda()

    def atualizar(self, jogador, projeteis_jogador, gerenciador_coletas=None):
        """
        Atualiza inimigos, chefe e proj├®teis.
        Retorna o total de dano causado ao jogador neste frame.
        """
        dano_no_jogador = 0

        if self.cooldown_colisao_chefe > 0:
            self.cooldown_colisao_chefe -= 1

        if self.tempo_transicao > 0:
            self.tempo_transicao -= 1
            if self.tempo_transicao == 0:
                self._gerar_onda_atual()
                self.mensagem_aviso = ""

        # 1. Naves inimigas comuns
        for inimigo in self.inimigos[:]:
            inimigo.atualizar(self.projeteis_inimigos)

            if inimigo.rect.top > SCREEN_HEIGHT:
                inimigo.pos_y = float(-inimigo.rect.height)
                inimigo.pos_x = float(random.randint(40, SCREEN_WIDTH - 90))
                inimigo.rect.x = int(inimigo.pos_x)
                inimigo.rect.y = int(inimigo.pos_y)

            if verificar_colisao(inimigo, jogador):
                dano_no_jogador += 1
                self.inimigos.remove(inimigo)
                continue

            for tiro in projeteis_jogador[:]:
                if verificar_colisao(inimigo, tiro):
                    projeteis_jogador.remove(tiro)
                    if inimigo.receber_dano(getattr(tiro, "dano", 1)):
                        if gerenciador_coletas is not None:
                            gerenciador_coletas.gerar_drop_espacial(
                                inimigo.rect.centerx, inimigo.rect.centery
                            )
                        self.inimigos.remove(inimigo)
                    break

        # 2. Chefe espacial
        if self.chefe is not None:
            self.chefe.atualizar(self.projeteis_inimigos)

            if verificar_colisao(self.chefe, jogador) and self.cooldown_colisao_chefe == 0:
                dano_no_jogador += 1
                self.cooldown_colisao_chefe = 45

            for tiro in projeteis_jogador[:]:
                if verificar_colisao(self.chefe, tiro):
                    projeteis_jogador.remove(tiro)
                    if self.chefe.receber_dano(getattr(tiro, "dano", 1)):
                        if gerenciador_coletas is not None:
                            gerenciador_coletas.gerar_drop_chefe(
                                self.chefe.rect.centerx, self.chefe.rect.centery
                            )
                        self.chefe = None
                        self.chefe_derrotado = True
                        self.projeteis_inimigos.clear()
                    break

        # 3. Proj├®teis inimigos
        for tiro in self.projeteis_inimigos[:]:
            tiro.atualizar()

            if tiro.fora_da_tela():
                self.projeteis_inimigos.remove(tiro)
                continue

            if verificar_colisao(tiro, jogador):
                dano_no_jogador += tiro.dano
                self.projeteis_inimigos.remove(tiro)

        # 4. Avan├ºa para a pr├│xima onda quando todos os inimigos forem derrotados
        if (
            self.tempo_transicao == 0
            and not self.inimigos
            and self.chefe is None
            and not self.chefe_derrotado
        ):
            self._agendar_proxima_onda()

        return dano_no_jogador

    def desenhar(self, tela):
        for inimigo in self.inimigos:
            inimigo.desenhar(tela)

        if self.chefe is not None:
            self.chefe.desenhar(tela)

        for tiro in self.projeteis_inimigos:
            tiro.desenhar(tela)

        if self.chefe_derrotado:
            texto = "Chefe derrotado!"
            cor_hud = AMARELO
        elif self.chefe is not None:
            texto = "CHEFE ESPACIAL"
            cor_hud = VERMELHO
        else:
            onda_exibida = min(self.onda_atual, self.total_ondas)
            texto = f"Onda: {onda_exibida}/{self.total_ondas}"
            cor_hud = BRANCO

        superficie = self.fonte_hud.render(texto, True, cor_hud)
        tela.blit(superficie, (SCREEN_WIDTH - superficie.get_width() - 20, 18))
        if self.tempo_transicao > 0 and self.mensagem_aviso:
            cor_aviso = VERMELHO if "CHEFE" in self.mensagem_aviso else AMARELO
            aviso = self.fonte_aviso.render(self.mensagem_aviso, True, cor_aviso)
            tela.blit(
                aviso,
                (
                    (SCREEN_WIDTH - aviso.get_width()) // 2,
                    (SCREEN_HEIGHT - aviso.get_height()) // 2 - 40,
                ),
            )
