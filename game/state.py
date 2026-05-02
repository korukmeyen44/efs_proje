"""
game/state.py
Tüm değiştirilebilir oyun durumu tek bir nesne içinde.
GameManager ve UI fonksiyonları bu nesneyi okur/günceller.
"""
import pygame
import settings


class GameState:
    def __init__(self):
        # Zaman
        self.su_an: int = 0
        self.son_tiklama_zamani: int = 0

        # Akış kontrolü
        self.oyun_durumu:   str  = "MENU"
        self.calisiyor:     bool = True
        self.istenen_eylem: str | None = None   # "sifirla" gibi tek seferlik eylemler

        # Ses / müzik
        self.ses_acik:   bool = True
        self.muzik_acik: bool = True

        # Kamera
        self.kamera_x: float = 0.0
        self.kamera_y: float = 0.0

        # Sayaçlar ve hız
        self.skor:                int   = 0
        self.sandik_sayaci:       int   = 0
        self.kayisi_sayaci:       int   = 0
        self.hizlanma_sayaci:     int   = 0
        self.sayac:               int   = 0
        self.mevcut_yaratik_hizi: float = settings.BASLANGIC_YARATIK_HIZI
        self.spawn_suresi:        float = settings.BASLANGIC_SPAWN_SURESI

        # Oyun bayrakları
        self.boss_geldi_mi:  bool = False
        self.oyun_bitti:     bool = False
        self.oyun_kazanildi: bool = False

        # Görsel
        self.kayan_yazilar: list = []
        self.arkaplan_blur        = None

        # Sprite grupları
        self.tum_sprite_grubu = pygame.sprite.Group()
        self.mermiler         = pygame.sprite.Group()
        self.yaratiklar       = pygame.sprite.Group()
        self.sandiklar        = pygame.sprite.Group()
        self.kayisilar        = pygame.sprite.Group()
        self.exp_parcalari    = pygame.sprite.Group()
        self.efektler         = pygame.sprite.Group()
        self.boss_grubu       = pygame.sprite.Group()
        self.boss_yetenekleri = pygame.sprite.Group()
        self.saticilar        = pygame.sprite.Group()

        # Oyuncu (oyunu_sifirla ile oluşturulur)
        self.oyuncu = None
