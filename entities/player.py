import pygame
import math
import settings
import core.asset_manager as am


class Oyuncu(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        # Temel özellikler
        self.maks_can   = settings.OYUNCU_MAKS_CAN
        self.can        = settings.OYUNCU_MAKS_CAN
        self.maks_kalkan= settings.OYUNCU_MAKS_KALKAN
        self.kalkan     = settings.OYUNCU_MAKS_KALKAN
        self.hasar      = settings.OYUNCU_BASLANGIC_HASAR
        self.kritik_sansi = settings.OYUNCU_BASLANGIC_KRITIK
        self.saldiri_hizi = settings.OYUNCU_BASLANGIC_SALDIRI_HIZI
        self.hareket_hizi = settings.OYUNCU_BASLANGIC_HIZ
        self.exp          = 0

        # Bomba becerisi
        self.bomba_bekleme_suresi = settings.BOMBA_BEKLEME_SURESI
        self.son_bomba_zamani     = -settings.BOMBA_BEKLEME_SURESI
        self.bomba_menzili        = settings.BOMBA_MENZILI
        self.bomba_yaricapi       = settings.BOMBA_YARICAPI
        self.bomba_hasari         = settings.BOMBA_HASARI

        # Zamanlayıcılar
        self.son_ates_zamani            = 0
        self.hasar_alma_beklemesi       = 0
        self.son_hasar_zamani           = pygame.time.get_ticks()
        self.son_kalkan_yenileme_zamani = pygame.time.get_ticks()

        # Animasyon
        self.yon              = "on"
        self.hareket_halinde  = False
        self.animasyon_indeksi = 0
        self.animasyon_sayaci  = 0

        self.image = am.karakter_gorselleri["dur"][self.yon] if am.karakter_gorselleri else pygame.Surface((settings.OYUNCU_BOYUT, settings.OYUNCU_BOYUT))
        self.rect  = self.image.get_rect()
        self.rect.center = (settings.HARITA_GENISLIK // 2, settings.HARITA_YUKSEKLIK // 2)
        self.mask  = pygame.mask.from_surface(self.image)

    def update(self):
        su_an = pygame.time.get_ticks()

        # 7 saniye hasar almadıysa kalkanı yenile
        if su_an - self.son_hasar_zamani >= 7000:
            if su_an - self.son_kalkan_yenileme_zamani >= 1000:
                if self.kalkan < self.maks_kalkan:
                    self.kalkan = min(self.maks_kalkan, self.kalkan + 5)
                self.son_kalkan_yenileme_zamani = su_an

        if self.hasar_alma_beklemesi > 0:
            self.hasar_alma_beklemesi -= 1

        # Hareket tuşlarını kontrol et
        dx, dy = 0, 0
        self.hareket_halinde = False
        tuslar = pygame.key.get_pressed()

        if tuslar[pygame.K_a]: dx -= 1; self.yon = "sol";  self.hareket_halinde = True
        if tuslar[pygame.K_d]: dx += 1; self.yon = "sag";  self.hareket_halinde = True
        if tuslar[pygame.K_w]: dy -= 1; self.yon = "arka"; self.hareket_halinde = True
        if tuslar[pygame.K_s]: dy += 1; self.yon = "on";   self.hareket_halinde = True

        if dx != 0 or dy != 0:
            uzunluk = math.hypot(dx, dy)
            dx = (dx / uzunluk) * self.hareket_hizi
            dy = (dy / uzunluk) * self.hareket_hizi

        if dx != 0 and 0 < self.rect.left + dx and self.rect.right + dx < settings.HARITA_GENISLIK:
            self.rect.x += dx
        if dy != 0 and 0 < self.rect.top + dy and self.rect.bottom + dy < settings.HARITA_YUKSEKLIK:
            self.rect.y += dy

        # Hasar alinca kisa sure yanip soner (5 framelik aralıklarla)
        if self.hasar_alma_beklemesi > 0 and (self.hasar_alma_beklemesi // 5) % 2 == 0:
            self.image = pygame.Surface((settings.OYUNCU_BOYUT, settings.OYUNCU_BOYUT), pygame.SRCALPHA)
            self.mask  = pygame.mask.from_surface(self.image)
        else:
            if am.karakter_gorselleri:
                if self.hareket_halinde:
                    self.animasyon_sayaci += 1
                    if self.animasyon_sayaci >= settings.ANIMASYON_HIZI:
                        self.animasyon_sayaci  = 0
                        self.animasyon_indeksi = (self.animasyon_indeksi + 1) % 2
                    self.image = am.karakter_gorselleri["kos"][self.yon][self.animasyon_indeksi]
                else:
                    self.animasyon_indeksi = 0
                    self.image = am.karakter_gorselleri["dur"][self.yon]
            self.mask = pygame.mask.from_surface(self.image)

    def hasar_al(self, miktar: int, ses_acik: bool) -> bool:
        """Hasari uygular. Gerçekten hasar aldıysa True döner."""
        if self.hasar_alma_beklemesi <= 0:
            if ses_acik and am.ses_hasar_al:
                am.ses_hasar_al.play()
            if self.kalkan > 0:
                self.kalkan -= miktar
                if self.kalkan < 0:
                    self.can    += self.kalkan   # negatif kalkan canı azaltır
                    self.kalkan  = 0
            else:
                self.can -= miktar
            self.hasar_alma_beklemesi = 60
            self.son_hasar_zamani     = pygame.time.get_ticks()
            return True
        return False
