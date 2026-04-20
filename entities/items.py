import pygame
import math
import core.asset_manager as am


class ToplanabilirEsya(pygame.sprite.Sprite):
    """Oyuncunun üzerine basarak topladığı taban sınıf."""

    def __init__(self, x, y, resim):
        super().__init__()
        self.image = resim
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
    """Oyuncuya yaklaşınca açılan satıcı NPC."""

    def __init__(self, x, y):
        super().__init__()
        self.image    = am.img_satici_kapali
        self.rect     = self.image.get_rect(center=(x, y))
        self.mask     = pygame.mask.from_surface(self.image)
        self.aktif_mi = False

    def update(self, oyuncu_pos, *_):
        mesafe = math.hypot(oyuncu_pos[0] - self.rect.centerx,
                            oyuncu_pos[1] - self.rect.centery)
        if mesafe < 300 and not self.aktif_mi:
            self.image    = am.img_satici_acik
            self.aktif_mi = True
        elif mesafe >= 300 and self.aktif_mi:
            self.image    = am.img_satici_kapali
            self.aktif_mi = False
