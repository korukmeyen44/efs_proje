import pygame
import settings

# Ekran ve saat nesneleri — display.init() çağrılana kadar None
ekran = None
saat  = None


def init():
    """Ekranı ve saati oluşturur. main.py'de settings'ten hemen sonra çağrılmalı."""
    global ekran, saat
    
    # Gerçek masaüstü çözünürlüğünü al
    info = pygame.display.Info()
    w, h = info.current_w, info.current_h
    
    try:
        ekran = pygame.display.set_mode((w, h), pygame.FULLSCREEN)
    except pygame.error:
        # Fullscreen başarısız olursa settings'teki varsayılanı kullan
        w, h = settings.EKRAN_GENISLIK, settings.EKRAN_YUKSEKLIK
        ekran = pygame.display.set_mode((w, h))
        
    pygame.display.set_caption("Escape From Sivas")
    saat = pygame.time.Clock()

    # Gerçekleşen boyutları settings'e aktar
    settings.EKRAN_GENISLIK, settings.EKRAN_YUKSEKLIK = ekran.get_size()
    settings.HARITA_GENISLIK = settings.EKRAN_GENISLIK * 2
    settings.HARITA_YUKSEKLIK = settings.EKRAN_YUKSEKLIK * 2


