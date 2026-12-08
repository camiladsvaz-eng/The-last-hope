import pygame

def verificar_colisao(objeto_a, objeto_b):

    retangulo_a = getattr(
        objeto_a, "rect_colisao",
        getattr(objeto_a, "rect", objeto_a))

    retangulo_b = getattr(
        objeto_b, "rect_colisao",
        getattr(objeto_b, "rect", objeto_b))

    return retangulo_a.colliderect(retangulo_b)
