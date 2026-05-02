import pygame
import settings

# Ekran ve saat nesneleri — display.init() çağrılana kadar None
ekran = None
saat  = None


def init():
    """Ekranı ve saati oluşturur. main.py'de settings'ten hemen sonra çağrılmalı."""
    global ekran, saat
    try:
        ekran = pygame.display.set_mode(
            (settings.EKRAN_GENISLIK, settings.EKRAN_YUKSEKLIK),
            pygame.FULLSCREEN
        )
    except pygame.error:
        ekran = pygame.display.set_mode(
            (settings.EKRAN_GENISLIK, settings.EKRAN_YUKSEKLIK)
        )
    pygame.display.set_caption("Escape From Sivas")
    saat = pygame.time.Clock()

    # Gerçek ekran boyutu ile settings'i güncelle (tam ekran çözünürlüğü değişmiş olabilir)
    gercek_g, gercek_y = ekran.get_size()
    settings.EKRAN_GENISLIK = gercek_g
    settings.EKRAN_YUKSEKLIK = gercek_y
    settings.HARITA_GENISLIK = gercek_g * 2
    settings.HARITA_YUKSEKLIK = gercek_y * 2

