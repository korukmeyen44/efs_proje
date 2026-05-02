import pygame
import math
import random
import settings
import core.asset_manager as am


class BossLazer(pygame.sprite.Sprite):
    """Boss'un lazer yeteneği — uyarı aşaması ardından saldırı aşamasına geçer."""

    def __init__(self, x, y, aci, ses_acik: bool):
        super().__init__()
        self.uzunluk  = 1800
        self.genislik = 200
        self.aci      = aci
        self.boss_x   = x
        self.boss_y   = y

        self.olusturma_zamani = pygame.time.get_ticks()
        self.uyari_suresi     = 1500
        self.saldiri_suresi   = 400
        self.asama            = "uyari"
        self.hasar_verdi_mi   = False
        self.ses_calindi      = False
        self._ses_acik        = ses_acik

        self._guncelle_gorsel()

    def _guncelle_gorsel(self):
        surf = pygame.Surface((self.uzunluk, self.genislik), pygame.SRCALPHA)
        surf.fill((255, 100, 0, 100) if self.asama == "uyari" else (255, 0, 0, 255))
        self.image = pygame.transform.rotate(surf, math.degrees(-self.aci))
        offset_x   = math.cos(self.aci) * (self.uzunluk / 2)
        offset_y   = math.sin(self.aci) * (self.uzunluk / 2)
        self.rect  = self.image.get_rect(center=(self.boss_x + offset_x, self.boss_y + offset_y))
        self.mask  = pygame.mask.from_surface(self.image)

    def update(self):
        su_an  = pygame.time.get_ticks()
        gecen  = su_an - self.olusturma_zamani
        if self.asama == "uyari" and gecen > self.uyari_suresi:
            self.asama = "saldiri"
            self._guncelle_gorsel()
            if not self.ses_calindi and self._ses_acik and am.ses_boss_yetenek:
                am.ses_boss_yetenek.play()
                self.ses_calindi = True
        if self.asama == "saldiri" and gecen > self.uyari_suresi + self.saldiri_suresi:
            self.kill()


class Boss(pygame.sprite.Sprite):
    """Ana boss sprite'ı — oyuncuyu takip eder ve lazer yeteneği kullanır."""

    def __init__(self, cam_x, cam_y):
        super().__init__()
        self.maks_can = settings.BOSS_MAKS_CAN
        self.can      = settings.BOSS_MAKS_CAN
        self.hiz      = settings.BOSS_HIZ
        self.hasar    = settings.BOSS_HASAR
        self.boyut    = settings.BOSS_BOYUT

        self.durum           = "hareket"
        self.yetenek_bekleme = settings.BOSS_YETENEK_BEKLEME
        self.son_yetenek     = pygame.time.get_ticks() - self.yetenek_bekleme + 3000
        self.aktif_yetenek   = None

        # Yeni animasyon sistemi
        self.animasyonlar = am.boss_animasyonlari_yukle(self.boyut)
        self.yon = "asagi"
        self.animasyon_indeksi = 0
        self.animasyon_sayaci = 0

        self.image = self.animasyonlar[self.yon][self.animasyon_indeksi] if self.animasyonlar else pygame.Surface((self.boyut, self.boyut))
        self.rect = self.image.get_rect()
        self.rect.midbottom = (cam_x + settings.EKRAN_GENISLIK // 2, cam_y - 100)
        self.mask = pygame.mask.from_surface(self.image)

    def update(self, oyuncu_pos, boss_yetenekleri, tum_sprite_grubu, ses_acik: bool):
        su_an = pygame.time.get_ticks()

        if self.durum == "yetenek_kullaniyor":
            # Yetenek kullanırken (lazer atarken) animasyonu sonlandır ve ilk kareyi kullan
            self.animasyon_indeksi = 0
            merkez = self.rect.center
            if self.animasyonlar:
                self.image = self.animasyonlar[self.yon][self.animasyon_indeksi]
            self.rect = self.image.get_rect(center=merkez)
            self.mask = pygame.mask.from_surface(self.image)
            if self.aktif_yetenek not in boss_yetenekleri:
                self.durum    = "hareket"
                self.son_yetenek = su_an
            return

        aci = math.atan2(oyuncu_pos[1] - self.rect.centery,
                         oyuncu_pos[0] - self.rect.centerx)
        self.rect.x += math.cos(aci) * self.hiz
        self.rect.y += math.sin(aci) * self.hiz

        # Yön belirleme
        if abs(math.cos(aci)) > abs(math.sin(aci)):
            self.yon = "sag" if math.cos(aci) > 0 else "sol"
        else:
            self.yon = "asagi" if math.sin(aci) > 0 else "yukari"

        # Animasyon güncelleme
        self.animasyon_sayaci += 1
        if self.animasyon_sayaci >= settings.ANIMASYON_HIZI:
            self.animasyon_sayaci = 0
            self.animasyon_indeksi = (self.animasyon_indeksi + 1) % 2

        # Görsel değişirken rect merkezini sabit tut (yatay kayma önlemi)
        merkez = self.rect.center
        if self.animasyonlar:
            self.image = self.animasyonlar[self.yon][self.animasyon_indeksi]
        self.rect = self.image.get_rect(center=merkez)
        self.mask = pygame.mask.from_surface(self.image)

        if su_an - self.son_yetenek > self.yetenek_bekleme:
            self.durum = "yetenek_kullaniyor"
            lazer = BossLazer(self.rect.centerx, self.rect.centery, aci, ses_acik)
            self.aktif_yetenek = lazer
            boss_yetenekleri.add(lazer)
            tum_sprite_grubu.add(lazer)


class Yaratik(pygame.sprite.Sprite):
    """Oyuncuyu takip eden düşman kangal sprite'ı."""

    def __init__(self, cam_x, cam_y):
        super().__init__()
        self.maks_can = settings.YARATIK_MAKS_CAN
        self.can      = settings.YARATIK_MAKS_CAN

        self.yon              = "on"
        self.animasyon_indeksi = 0
        self.animasyon_sayaci  = 0

        self.image = am.kangal_gorselleri[self.yon][0] if am.kangal_gorselleri else pygame.Surface((settings.YARATIK_BOYUT, settings.YARATIK_BOYUT))
        self.rect  = self.image.get_rect()

        kenar = random.choice(["ust", "alt", "sol", "sag"])
        if kenar == "ust":
            self.rect.midbottom = (random.randint(int(cam_x), int(cam_x + settings.EKRAN_GENISLIK)), int(cam_y))
        elif kenar == "alt":
            self.rect.midtop    = (random.randint(int(cam_x), int(cam_x + settings.EKRAN_GENISLIK)), int(cam_y + settings.EKRAN_YUKSEKLIK))
        elif kenar == "sol":
            self.rect.midright  = (int(cam_x), random.randint(int(cam_y), int(cam_y + settings.EKRAN_YUKSEKLIK)))
        else:
            self.rect.midleft   = (int(cam_x + settings.EKRAN_GENISLIK), random.randint(int(cam_y), int(cam_y + settings.EKRAN_YUKSEKLIK)))

        self.mask = pygame.mask.from_surface(self.image)

    def update(self, oyuncu_pos, yaratik_hizi: float):
        aci = math.atan2(oyuncu_pos[1] - self.rect.centery,
                         oyuncu_pos[0] - self.rect.centerx)
        self.rect.x += math.cos(aci) * yaratik_hizi
        self.rect.y += math.sin(aci) * yaratik_hizi

        if abs(math.cos(aci)) > abs(math.sin(aci)):
            self.yon = "sag" if math.cos(aci) > 0 else "sol"
        else:
            self.yon = "on"  if math.sin(aci) > 0 else "arka"

        self.animasyon_sayaci += 1
        if self.animasyon_sayaci >= settings.ANIMASYON_HIZI:
            self.animasyon_sayaci  = 0
            self.animasyon_indeksi = (self.animasyon_indeksi + 1) % 2

        if am.kangal_gorselleri:
            self.image = am.kangal_gorselleri[self.yon][self.animasyon_indeksi]
        self.mask  = pygame.mask.from_surface(self.image)
