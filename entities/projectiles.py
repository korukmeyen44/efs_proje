import pygame
import math
import settings


class Mermi(pygame.sprite.Sprite):
    """Oyuncunun attığı mermi."""

    def __init__(self, x, y, hedef_x, hedef_y, hasar: int, is_crit: bool):
        super().__init__()
        self.image = pygame.Surface((15, 15))
        self.image.fill(settings.TURUNCU if is_crit else settings.SARI)
        self.rect    = self.image.get_rect(center=(x, y))
        self.hasar   = hasar
        self.is_crit = is_crit

        aci     = math.atan2(hedef_y - y, hedef_x - x)
        self.dx = math.cos(aci) * settings.MERMI_HIZI
        self.dy = math.sin(aci) * settings.MERMI_HIZI

    def update(self):
        self.rect.x += int(self.dx)
        self.rect.y += int(self.dy)
        if (self.rect.right < 0 or self.rect.left > settings.HARITA_GENISLIK
                or self.rect.bottom < 0 or self.rect.top > settings.HARITA_YUKSEKLIK):
            self.kill()


class Patlama(pygame.sprite.Sprite):
    """Bomba patlaması görsel efekti."""

    def __init__(self, x, y, yaricap: int):
        super().__init__()
        self.maks_yaricap   = yaricap
        self.mevcut_yaricap = 10
        self.buyume_hizi    = 15
        self.image = pygame.Surface((yaricap * 2, yaricap * 2), pygame.SRCALPHA)
        self.rect  = self.image.get_rect(center=(x, y))

    def update(self):
        self.mevcut_yaricap += self.buyume_hizi
        if self.mevcut_yaricap >= self.maks_yaricap:
            self.kill()
        else:
            r = self.maks_yaricap
            self.image.fill((0, 0, 0, 0))
            # Renkleri settings'ten çekmek daha iyi olurdu ama patlama efekti özel olduğu için burada kalsın veya settings'e eklenebilir.
            pygame.draw.circle(self.image, (255,  69,  0, 150), (r, r), self.mevcut_yaricap)
            pygame.draw.circle(self.image, (255, 215,  0, 200), (r, r), int(self.mevcut_yaricap * 0.7))
