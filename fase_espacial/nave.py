import pygame
from pathlib import Path

class Nave:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 70, 70)
        self.velocidade = 5
        self.projeteis = []
        self.intervalo_disparo = 350
        self.intervalo_powerup = 180
        self.ultimo_disparo = 0

        # Power-up de disparo
        self.powerup_ate = 0
        self.duracao_powerup = 7000

        caminho_nave = (
            Path(__file__).resolve().parent
            / "assets"
            / "nave_teste.png"
        )

        self.imagem = pygame.image.load(
            str(caminho_nave)
        ).convert_alpha()

        #Som tiro
        caminho_som = (
            Path(__file__).resolve().parent.parent
            / "assets"
            / "sons"
            / "tiro.mp3"
        )

        self.som_tiro = pygame.mixer.Sound(str(caminho_som))
        self.som_tiro.set_volume(0.4)
        self.imagem = pygame.transform.scale(self.imagem, (100, 100))

        # Imagem do laser da nave do herói
        caminho_laser = (
            Path(__file__).resolve().parent
            / "assets"
            / "laser_ciano.png"
        )

        self.imagem_laser = pygame.image.load(
            str(caminho_laser)
        ).convert_alpha()

    def mover(self, teclas, largura, altura):
        # Movimentação horizontal
        if (teclas[pygame.K_LEFT] or teclas[pygame.K_a]):
            self.rect.x -= self.velocidade

        if (teclas[pygame.K_RIGHT] or teclas[pygame.K_d]):
            self.rect.x += self.velocidade

        # Movimentação vertical
        if (teclas[pygame.K_UP] or teclas[pygame.K_w]):
            self.rect.y -= self.velocidade

        if (teclas[pygame.K_DOWN] or teclas[pygame.K_s]):
            self.rect.y += self.velocidade

        # Impede a nave de sair da tela
        self.rect.clamp_ip(pygame.Rect(0, 0, largura, altura))

    def disparar(self):
        tempo_atual = pygame.time.get_ticks()

        intervalo_atual = (
            self.intervalo_powerup
            if tempo_atual < self.powerup_ate
            else self.intervalo_disparo
        )

        if tempo_atual - self.ultimo_disparo >= intervalo_atual:
            
            # Disparo lateral esquerdo
            projetil_esquerdo = pygame.Rect(
                self.rect.left + 2,
                self.rect.top + 45,
                6, 15
            )

            # Disparo lateral direito
            projetil_direito = pygame.Rect(
                self.rect.right - 8,
                self.rect.top + 45,
                6, 15
            )

            self.projeteis.append(projetil_esquerdo)
            self.projeteis.append(projetil_direito)

            # Verifica se o power-up está ativo
            if tempo_atual < self.powerup_ate:

                # Disparo central pela ponta da nave
                projetil_central = pygame.Rect(
                    self.rect.centerx - 3,
                    self.rect.top,
                    6, 15
                )

                self.projeteis.append(projetil_central)

            self.ultimo_disparo = tempo_atual
            self.som_tiro.play()

    def ativar_powerup(self):
        self.powerup_ate = (
            pygame.time.get_ticks() + self.duracao_powerup)

    def atualizar_projeteis(self):

        tempo_atual = pygame.time.get_ticks()

        # Velocidade normal: 10
        # Velocidade com power-up: 16
        velocidade_projetil = (
            16 if tempo_atual < self.powerup_ate else 10
        )

        for projetil in self.projeteis:
            projetil.y -= velocidade_projetil

        self.projeteis = [
            projetil for projetil in self.projeteis
            if projetil.bottom > 0]
        
    def desenhar(self, tela):
        posicao = self.imagem.get_rect(center=self.rect.center)
        tela.blit(self.imagem, posicao)

    def desenhar_projeteis(self, tela):

        for projetil in self.projeteis:
            imagem_laser_maior = pygame.transform.scale(
                self.imagem_laser,
                (
                    int(self.imagem_laser.get_width() * 1.2),
                    int(self.imagem_laser.get_height() * 1.2)
                ))

            posicao = imagem_laser_maior.get_rect(
                center=projetil.center)
            tela.blit(imagem_laser_maior, posicao)