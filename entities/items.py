import pygame
import math
import settings
import core.asset_manager as am


class ToplanabilirEsya(pygame.sprite.Sprite):
    """Oyuncunun üzerine basınca topladığı eşyalar için temel sınıf."""

    def __init__(self, x, y, resim):
        super().__init__()
        self.image = resim if resim else pygame.Surface((30, 30))
        self.rect  = self.image.get_rect(center=(x, y))


class Sandik(ToplanabilirEsya):
    def __init__(self, x, y):
        super().__init__(x, y, am.img_sandik)


class Kayisi(ToplanabilirEsya):
    def __init__(self, x, y):
        super().__init__(x, y, am.img_kayisi)


class ExpParcasi(ToplanabilirEsya):
    def __init__(self, x, y):
        super().__init__(x, y, am.img_exp)


class Satici(pygame.sprite.Sprite):
    """Oyuncuya yaklaşınca görselı değişen satıcı NPC."""

    def __init__(self, x, y):
        super().__init__()
        self.image    = am.img_satici_kapali if am.img_satici_kapali else pygame.Surface((70, 100))
        self.rect     = self.image.get_rect(center=(x, y))
        self.mask     = pygame.mask.from_surface(self.image)
        self.aktif_mi = False

    def update(self, oyuncu_pos, *_):
        mesafe = math.hypot(oyuncu_pos[0] - self.rect.centerx,
                            oyuncu_pos[1] - self.rect.centery)
        if mesafe < settings.SATICI_ALGILAMA_MESAFESI and not self.aktif_mi:
            if am.img_satici_acik: self.image = am.img_satici_acik
            self.aktif_mi = True
        elif mesafe >= settings.SATICI_ALGILAMA_MESAFESI and self.aktif_mi:
            if am.img_satici_kapali: self.image = am.img_satici_kapali
            self.aktif_mi = False
