
import pygame

class Nave:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 70, 70)
        self.velocidade = 5
        self.projeteis = []
        self.intervalo_disparo = 350
        self.ultimo_disparo = 0
        self.imagem = pygame.image.load("fase_espacial/imagens/nave_teste.png").convert_alpha()
        self.imagem = pygame.transform.scale(self.imagem, (100, 100))

    def mover(self, teclas, largura, altura):
        if teclas[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.velocidade

        if teclas[pygame.K_RIGHT] and self.rect.right < largura:
            self.rect.x += self.velocidade

        if teclas[pygame.K_UP] and self.rect.top > 0:
            self.rect.y -= self.velocidade

        if teclas[pygame.K_DOWN] and self.rect.bottom < altura:
            self.rect.y += self.velocidade

        self.rect.clamp_ip(pygame.Rect(0, 0, largura, altura))

    def disparar(self):

        tempo_atual = pygame.time.get_ticks()

        if tempo_atual - self.ultimo_disparo >= self.intervalo_disparo:

            projetil = pygame.Rect(
                self.rect.centerx - 3,
                self.rect.top,
                6, 15)

            self.projeteis.append(projetil)

            self.ultimo_disparo = tempo_atual

    def atualizar_projeteis(self):

        for projetil in self.projeteis:
            projetil.y -= 8

        self.projeteis = [
            projetil for projetil in self.projeteis
            if projetil.bottom > 0]

    def desenhar(self, tela):
        posicao = self.imagem.get_rect(center=self.rect.center)
        tela.blit(self.imagem, posicao)

    def desenhar_projeteis(self, tela):

        for projetil in self.projeteis:
            pygame.draw.rect(tela, (255, 140, 0), projetil)