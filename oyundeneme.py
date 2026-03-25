import pygame
import random
import math

# --- Ayarlar ve Sabitler ---
pygame.init()
pygame.mixer.init()

info = pygame.display.Info()
EKRAN_GENISLIK = info.current_w  
EKRAN_YUKSEKLIK = info.current_h 

HARITA_GENISLIK = EKRAN_GENISLIK * 2
HARITA_YUKSEKLIK = EKRAN_YUKSEKLIK * 2
FPS = 120

# Renkler (RGB)
SIYAH = (0, 0, 0)
BEYAZ = (240, 240, 240)
GRI = (100, 100, 100)
ACIK_GRI = (200, 200, 200)
YESIL = (46, 204, 113)
KOYU_YESIL = (30, 132, 73)
KIRMIZI = (231, 76, 60)
KOYU_KIRMIZI = (192, 57, 43)
SARI = (241, 196, 15)
MAVI = (52, 152, 219)
TURUNCU = (230, 126, 34)
KAHVERENGI = (139, 69, 19)
MOR = (142, 68, 173) 

# Oyun Mekaniği
OYUNCU_BOYUT = 100
YARATIK_BOYUT = 80
MERMI_HIZI = 20
BASLANGIC_YARATIK_HIZI = 1
BASLANGIC_SPAWN_SURESI = 120
ANIMASYON_HIZI = 10 

try:
    ekran = pygame.display.set_mode((EKRAN_GENISLIK, EKRAN_YUKSEKLIK), pygame.FULLSCREEN)
except pygame.error:
    ekran = pygame.display.set_mode((EKRAN_GENISLIK, EKRAN_YUKSEKLIK))

pygame.display.set_caption("Escape From Sivas")
saat = pygame.time.Clock()

# Global Ayarlar
ses_acik = True
muzik_acik = True
kamera_x = 0
kamera_y = 0

# ==========================================
# ÖZEL FONT YÜKLEME SİSTEMİ
# ==========================================
def font_yukle(dosya_adi, boyut, fallback_bold=False):
    """ Özel font dosyasını yükler. Bulamazsa standart sistem fontuna döner. """
    try:
        return pygame.font.Font(dosya_adi, boyut)
    except:
        print(f"UYARI: {dosya_adi} bulunamadı, varsayılan font kullanılıyor.")
        return pygame.font.SysFont("arial", boyut, bold=fallback_bold)

# 1. Ana Menü Fontları (pixel1.ttf)
font_buyuk = font_yukle("pixel1.ttf", 80, True)  # Başlıklar
font_orta = font_yukle("pixel1.ttf", 50)         # Alt başlıklar
font_kucuk = font_yukle("pixel1.ttf", 30)        # Butonlar
font_oyun_skor = font_yukle("pixel1.ttf", 40, True) # Sol üst skor
font_oyun_stat = font_yukle("pixel1.ttf", 35)       # İkon yanındaki yazılar
font_kayan_yazi = font_yukle("pixel1.ttf", 28, True)# Sandık yazıları
font_debug = font_yukle("pixel1.ttf", 25)           # Bar içindeki sayılar (Can/Kalkan)


# ==========================================
# RESİM VE SES YÜKLEME
# ==========================================

img_anamenu = None
anamenu_rect = None

try:
    img_anamenu = pygame.image.load("anamenu2.png").convert()
    anamenu_rect = img_anamenu.get_rect(center=(EKRAN_GENISLIK/2, EKRAN_YUKSEKLIK/2))
except:
    img_anamenu = None

# --- SESLER ---
try:
    ses_olum = pygame.mixer.Sound("olum_sesi.mp3") 
    ses_olum.set_volume(0.5)
except:
    ses_olum = None
try:
    ses_ates = pygame.mixer.Sound("ates_sesi.mp3")
    ses_ates.set_volume(0.4) 
except:
    ses_ates = None
try:
    ses_sandik = pygame.mixer.Sound("sandik_sesi.mp3")
    ses_sandik.set_volume(0.6) 
except:
    ses_sandik = None
try:
    ses_patlama = pygame.mixer.Sound("patlama_sesi.mp3") 
    ses_patlama.set_volume(0.7) 
except:
    ses_patlama = None
try:
    ses_boss_yetenek = pygame.mixer.Sound("boss_yetenek.mp3") 
    ses_boss_yetenek.set_volume(0.6) 
except:
    ses_boss_yetenek = None
try:
    ses_hasar_al = pygame.mixer.Sound("ses_karakter_hasaralma.mp3") 
    ses_hasar_al.set_volume(0.8) 
except:
    ses_hasar_al = None
try:
    ses_kayisi = pygame.mixer.Sound("ses_kayisi.mp3") 
    ses_kayisi.set_volume(0.8) 
except:
    ses_kayisi = None
try:
    pygame.mixer.music.load("anamenu_muzik.mp3") 
    pygame.mixer.music.set_volume(0.3)
    if muzik_acik:
        pygame.mixer.music.play(-1)
except:
    pass

try:
    img_sandik = pygame.image.load("sandik.png").convert_alpha()
    img_sandik = pygame.transform.scale(img_sandik, (60, 60))
except:
    img_sandik = pygame.Surface((60, 60))
    img_sandik.fill(KAHVERENGI)
    pygame.draw.rect(img_sandik, SARI, (0, 25, 60, 10)) 
    pygame.draw.rect(img_sandik, SARI, (25, 20, 10, 20)) 

try:
    img_kayisi = pygame.image.load("kayisi.png").convert_alpha()
    img_kayisi = pygame.transform.scale(img_kayisi, (40, 40))
except:
    img_kayisi = pygame.Surface((40, 40))
    img_kayisi.fill(TURUNCU)

try:
    img_exp = pygame.image.load("exp_gorsel.png").convert_alpha()
    img_exp = pygame.transform.scale(img_exp, (45, 45))
except:
    img_exp = pygame.Surface((45, 45))
    img_exp.fill(MAVI)

try:
    img_satici_kapali = pygame.image.load("satici_kapali.png").convert_alpha()
    img_satici_kapali = pygame.transform.scale(img_satici_kapali, (70, 100))
except:
    img_satici_kapali = pygame.Surface((70, 100))
    img_satici_kapali.fill(MOR)

try:
    img_satici_acik = pygame.image.load("satici_acik.png").convert_alpha()
    img_satici_acik = pygame.transform.scale(img_satici_acik, (70, 100))
except:
    img_satici_acik = pygame.Surface((70, 100))
    img_satici_acik.fill(SARI)

def resim_yukle(dosya_adi, renk, boyut, yon_isareti=None):
    try:
        img = pygame.image.load(dosya_adi).convert_alpha()
        img = pygame.transform.scale(img, boyut)
        return img
    except FileNotFoundError:
        surf = pygame.Surface(boyut)
        surf.fill(renk)
        if yon_isareti == "sag": pygame.draw.rect(surf, SIYAH, (boyut[0]-20, 10, 20, 20))
        elif yon_isareti == "sol": pygame.draw.rect(surf, SIYAH, (0, 10, 20, 20))
        elif yon_isareti == "on": pygame.draw.rect(surf, SIYAH, (10, boyut[1]-20, 20, 20)) 
        elif yon_isareti == "arka": pygame.draw.rect(surf, SIYAH, (10, 0, 20, 20)) 
        return surf

# Buton resimleri (Boyları uzatıldı)
img_btn_oyun = resim_yukle("buton_oyun.png", YESIL, (300, 100))
img_btn_ayarlar = resim_yukle("buton_ayarlar.png", MAVI, (300, 100))
img_btn_gelistiriciler = resim_yukle("buton_gelistiriciler.png", SARI, (300, 100))
img_btn_cikis = resim_yukle("buton_cikis.png", KIRMIZI, (300, 100))

def resimli_buton_ciz(img, x, y, action=None):
    rect = img.get_rect(topleft=(x, y))
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()
    
    # Varsayılan halini çizelim, değiştirirsek yedek kalsın
    gosterilecek_img = img

    if rect.collidepoint(mouse):
        # Hover efekti: Parçacıkları aydınlatmak için kopyasını alıp renk ekliyoruz
        gosterilecek_img = img.copy()
        gosterilecek_img.fill((50, 50, 50), special_flags=pygame.BLEND_RGB_ADD)
        
        if click[0] == 1 and action is not None:
            pygame.time.delay(150)
            return action

    ekran.blit(gosterilecek_img, rect)
    return None

def resim_listesi_yukle(temel_isim, renk, boyut, yon_isareti):
    frame_listesi = []
    for i in range(1, 3): 
        dosya_adi = f"{temel_isim}_{i}.png"
        try:
            img = pygame.image.load(dosya_adi).convert_alpha()
            img = pygame.transform.scale(img, boyut)
            frame_listesi.append(img)
        except FileNotFoundError:
            surf = pygame.Surface(boyut)
            surf.fill(renk)
            if yon_isareti == "sag": pygame.draw.rect(surf, SIYAH, (boyut[0]-20, 10, 20, 20))
            elif yon_isareti == "sol": pygame.draw.rect(surf, SIYAH, (0, 10, 20, 20))
            elif yon_isareti == "on": pygame.draw.rect(surf, SIYAH, (10, boyut[1]-20, 20, 20)) 
            elif yon_isareti == "arka": pygame.draw.rect(surf, SIYAH, (10, 0, 20, 20))
            numara = font_debug.render(str(i), True, SIYAH)
            surf.blit(numara, (boyut[0]/2 - 5, int(boyut[1]/2 - 10)))
            frame_listesi.append(surf)
    return frame_listesi

def icon_yukle(dosya_adi, renk, ozel_boyut=None):
    boyut = ozel_boyut if ozel_boyut else (55, 55) 
    try:
        img = pygame.image.load(dosya_adi).convert_alpha()
        img = pygame.transform.scale(img, boyut)
        return img
    except FileNotFoundError:
        surf = pygame.Surface(boyut)
        surf.fill(renk)
        pygame.draw.rect(surf, SIYAH, (0, 0, boyut[0], boyut[1]), 2) 
        if dosya_adi == "icon_bomba.png":
            yazi = font_debug.render("B", True, SIYAH)
            surf.blit(yazi, (15, 10))
        return surf

icon_hasar = icon_yukle("icon_hasar.jpg", KOYU_KIRMIZI, (60, 60))
icon_saldiri = icon_yukle("icon_saldiri.png", SARI, (60, 60))
icon_kritik = icon_yukle("icon_kritik.jpg", MAVI, (60, 60))
icon_hiz = icon_yukle("icon_hiz.png", YESIL, (60, 60))
icon_bomba = icon_yukle("icon_bomba.png", GRI, (65, 65)) 

karakter_gorselleri = {
    "dur": { 
        "sag": resim_yukle("dur_sag.png", KOYU_YESIL, (OYUNCU_BOYUT, OYUNCU_BOYUT), "sag"),
        "sol": resim_yukle("dur_sol.png", KOYU_YESIL, (OYUNCU_BOYUT, OYUNCU_BOYUT), "sol"),
        "on": resim_yukle("kos_on_2.png", KOYU_YESIL, (OYUNCU_BOYUT, OYUNCU_BOYUT), "on"),     
        "arka": resim_yukle("kos_arka_2.png", KOYU_YESIL, (OYUNCU_BOYUT, OYUNCU_BOYUT), "arka") 
    },
    "kos": { 
        "sag": resim_listesi_yukle("kos_sag", YESIL, (OYUNCU_BOYUT, OYUNCU_BOYUT), "sag"),
        "sol": resim_listesi_yukle("kos_sol", YESIL, (OYUNCU_BOYUT, OYUNCU_BOYUT), "sol"),
        "on": resim_listesi_yukle("kos_on", YESIL, (OYUNCU_BOYUT, OYUNCU_BOYUT), "on"),
        "arka": resim_listesi_yukle("kos_arka", YESIL, (OYUNCU_BOYUT, OYUNCU_BOYUT), "arka")
    }
}

kangal_gorselleri = {
    "sag": resim_listesi_yukle("kangal_sag", KIRMIZI, (YARATIK_BOYUT, YARATIK_BOYUT), "sag"),
    "sol": resim_listesi_yukle("kangal_sol", KIRMIZI, (YARATIK_BOYUT, YARATIK_BOYUT), "sol"),
    "on": resim_listesi_yukle("kangal_on", KIRMIZI, (YARATIK_BOYUT, YARATIK_BOYUT), "on"),    
    "arka": resim_listesi_yukle("kangal_arka", KIRMIZI, (YARATIK_BOYUT, YARATIK_BOYUT), "arka")
}

try:
    img_zemin = pygame.image.load("zemin.jpg").convert()
    img_zemin = pygame.transform.scale(img_zemin, (HARITA_GENISLIK, HARITA_YUKSEKLIK))
except:
    img_zemin = pygame.Surface((HARITA_GENISLIK, HARITA_YUKSEKLIK))
    img_zemin.fill(BEYAZ)

# ==========================================
# SINIFLAR
# ==========================================

class Oyuncu(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.maks_can = 50
        self.can = 50
        self.maks_kalkan = 50
        self.kalkan = 50
        self.hasar = 25              
        self.kritik_sansi = 15       
        self.saldiri_hizi = 2.5      
        self.hareket_hizi = 8        
        self.exp = 0
        
        self.bomba_bekleme_suresi = 10000 
        self.son_bomba_zamani = -10000     
        self.bomba_menzili = 400           
        self.bomba_yaricapi = 180          
        self.bomba_hasari = 100            

        self.son_ates_zamani = 0     
        self.hasar_alma_beklemesi = 0 
        self.son_hasar_zamani = pygame.time.get_ticks()
        self.son_kalkan_yenileme_zamani = pygame.time.get_ticks()

        self.yon = "on"
        self.hareket_halinde = False
        self.animasyon_indeksi = 0 
        self.animasyon_sayaci = 0  
        self.image = karakter_gorselleri["dur"][self.yon]
        self.rect = self.image.get_rect()
        self.rect.center = (HARITA_GENISLIK // 2, HARITA_YUKSEKLIK // 2)
        self.mask = pygame.mask.from_surface(self.image)

    def update(self):
        su_an = pygame.time.get_ticks()
        if su_an - self.son_hasar_zamani >= 7000:
            if su_an - self.son_kalkan_yenileme_zamani >= 1000:
                if self.kalkan < self.maks_kalkan:
                    self.kalkan = min(self.maks_kalkan, self.kalkan + 5)
                self.son_kalkan_yenileme_zamani = su_an

        if self.hasar_alma_beklemesi > 0:
            self.hasar_alma_beklemesi -= 1

        dx = 0
        dy = 0
        self.hareket_halinde = False
        tuslar = pygame.key.get_pressed()
        
        if tuslar[pygame.K_a]: dx -= 1; self.yon = "sol"; self.hareket_halinde = True
        if tuslar[pygame.K_d]: dx += 1; self.yon = "sag"; self.hareket_halinde = True
        if tuslar[pygame.K_w]: dy -= 1; self.yon = "arka"; self.hareket_halinde = True
        if tuslar[pygame.K_s]: dy += 1; self.yon = "on"; self.hareket_halinde = True

        if dx != 0 or dy != 0:
            uzunluk = math.hypot(dx, dy)
            dx = (dx / uzunluk) * self.hareket_hizi
            dy = (dy / uzunluk) * self.hareket_hizi

        if dx != 0 and self.rect.left + dx > 0 and self.rect.right + dx < HARITA_GENISLIK: self.rect.x += dx
        if dy != 0 and self.rect.top + dy > 0 and self.rect.bottom + dy < HARITA_YUKSEKLIK: self.rect.y += dy

        if self.hasar_alma_beklemesi > 0 and (self.hasar_alma_beklemesi // 5) % 2 == 0:
            self.image = pygame.Surface((OYUNCU_BOYUT, OYUNCU_BOYUT), pygame.SRCALPHA)
            self.mask = pygame.mask.from_surface(self.image)
        else:
            if self.hareket_halinde:
                self.animasyon_sayaci += 1
                if self.animasyon_sayaci >= ANIMASYON_HIZI:
                    self.animasyon_sayaci = 0
                    self.animasyon_indeksi = (self.animasyon_indeksi + 1) % 2
                self.image = karakter_gorselleri["kos"][self.yon][self.animasyon_indeksi]
            else:
                self.animasyon_indeksi = 0
                self.image = karakter_gorselleri["dur"][self.yon]
            self.mask = pygame.mask.from_surface(self.image) 

    def hasar_al(self, miktar):
        if self.hasar_alma_beklemesi <= 0:
            if ses_acik and ses_hasar_al:
                ses_hasar_al.play()
            
            if self.kalkan > 0:
                self.kalkan -= miktar
                if self.kalkan < 0:
                    self.can += self.kalkan
                    self.kalkan = 0
            else:
                self.can -= miktar
            self.hasar_alma_beklemesi = 60 
            self.son_hasar_zamani = pygame.time.get_ticks()
            return True
        return False

# --- BOSS ALAN/LAZER YETENEĞİ ---
class BossLazer(pygame.sprite.Sprite):
    def __init__(self, x, y, aci):
        super().__init__()
        self.uzunluk = 1800 
        self.genislik = 200 
        self.aci = aci
        self.boss_x = x
        self.boss_y = y
        
        self.olusturma_zamani = pygame.time.get_ticks()
        self.uyari_suresi = 1500 
        self.saldiri_suresi = 400 
        self.asama = "uyari"
        self.hasar_verdi_mi = False
        self.ses_calindi = False
        
        self.guncelle_gorsel()

    def guncelle_gorsel(self):
        surf = pygame.Surface((self.uzunluk, self.genislik), pygame.SRCALPHA)
        if self.asama == "uyari":
            surf.fill((255, 100, 0, 100)) 
        else:
            surf.fill((255, 0, 0, 255)) 

        self.image = pygame.transform.rotate(surf, math.degrees(-self.aci))
        offset_x = math.cos(self.aci) * (self.uzunluk / 2)
        offset_y = math.sin(self.aci) * (self.uzunluk / 2)
        self.rect = self.image.get_rect(center=(self.boss_x + offset_x, self.boss_y + offset_y))
        self.mask = pygame.mask.from_surface(self.image)

    def update(self):
        su_an = pygame.time.get_ticks()
        gecen = su_an - self.olusturma_zamani
        if self.asama == "uyari" and gecen > self.uyari_suresi:
            self.asama = "saldiri"
            self.guncelle_gorsel()
            if not self.ses_calindi and ses_acik and ses_boss_yetenek:
                ses_boss_yetenek.play()
                self.ses_calindi = True
        if self.asama == "saldiri" and gecen > self.uyari_suresi + self.saldiri_suresi:
            self.kill()

class Boss(pygame.sprite.Sprite):
    def __init__(self, cam_x, cam_y):
        super().__init__()
        self.maks_can = 5000
        self.can = 5000
        self.hiz = 3.0 
        self.hasar = 40 
        
        self.durum = "hareket" 
        self.yetenek_bekleme = 8000 
        self.son_yetenek = pygame.time.get_ticks() - self.yetenek_bekleme + 3000 
        self.aktif_yetenek = None
        
        self.boyut = 250
        try:
            self.image = pygame.image.load("boss.jpg").convert_alpha()
            self.image = pygame.transform.scale(self.image, (self.boyut, self.boyut))
        except:
            self.image = pygame.Surface((self.boyut, self.boyut), pygame.SRCALPHA)
            merkez = self.boyut / 2
            noktalar = [
                (merkez, 0), (self.boyut, merkez * 0.5), (self.boyut, merkez * 1.5),
                (merkez, self.boyut), (0, merkez * 1.5), (0, merkez * 0.5)
            ]
            pygame.draw.polygon(self.image, MOR, noktalar)
            pygame.draw.polygon(self.image, SIYAH, noktalar, 5) 
        
        self.rect = self.image.get_rect()
        self.rect.midbottom = (cam_x + EKRAN_GENISLIK // 2, cam_y - 100)
        self.mask = pygame.mask.from_surface(self.image)

    def update(self, oyuncu_pos):
        su_an = pygame.time.get_ticks()

        if self.durum == "yetenek_kullaniyor":
            if self.aktif_yetenek not in boss_yetenekleri:
                self.durum = "hareket"
                self.son_yetenek = su_an
            return

        aci = math.atan2(oyuncu_pos[1] - self.rect.centery, oyuncu_pos[0] - self.rect.centerx)
        self.rect.x += math.cos(aci) * self.hiz
        self.rect.y += math.sin(aci) * self.hiz

        if su_an - self.son_yetenek > self.yetenek_bekleme:
            self.durum = "yetenek_kullaniyor"
            self.aktif_yetenek = BossLazer(self.rect.centerx, self.rect.centery, aci)
            boss_yetenekleri.add(self.aktif_yetenek)
            tum_sprite_grubu.add(self.aktif_yetenek)

class Patlama(pygame.sprite.Sprite):
    def __init__(self, x, y, yaricap):
        super().__init__()
        self.x = x
        self.y = y
        self.maks_yaricap = yaricap
        self.mevcut_yaricap = 10
        self.buyume_hizi = 15 
        self.image = pygame.Surface((yaricap*2, yaricap*2), pygame.SRCALPHA)
        self.rect = self.image.get_rect(center=(x, y))

    def update(self):
        self.mevcut_yaricap += self.buyume_hizi
        if self.mevcut_yaricap >= self.maks_yaricap: self.kill()
        else:
            self.image.fill((0,0,0,0)) 
            pygame.draw.circle(self.image, (255, 69, 0, 150), (self.maks_yaricap, self.maks_yaricap), self.mevcut_yaricap)
            pygame.draw.circle(self.image, (255, 215, 0, 200), (self.maks_yaricap, self.maks_yaricap), int(self.mevcut_yaricap*0.7))

class Mermi(pygame.sprite.Sprite):
    def __init__(self, x, y, hedef_x, hedef_y, hasar, is_crit):
        super().__init__()
        self.image = pygame.Surface((15, 15))
        self.image.fill(TURUNCU if is_crit else SARI)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.hasar = hasar
        self.is_crit = is_crit
        aci = math.atan2(hedef_y - y, hedef_x - x)
        self.dx = math.cos(aci) * MERMI_HIZI
        self.dy = math.sin(aci) * MERMI_HIZI

    def update(self):
        self.rect.x += int(self.dx)
        self.rect.y += int(self.dy)
        if (self.rect.right < 0 or self.rect.left > HARITA_GENISLIK or 
            self.rect.bottom < 0 or self.rect.top > HARITA_YUKSEKLIK): self.kill()

class Yaratik(pygame.sprite.Sprite):
    def __init__(self, cam_x, cam_y): 
        super().__init__()
        self.maks_can = 50
        self.can = 50
        self.yon = "on" 
        self.animasyon_indeksi = 0
        self.animasyon_sayaci = 0
        self.image = kangal_gorselleri[self.yon][0]
        self.rect = self.image.get_rect()
        
        kenar = random.choice(['ust', 'alt', 'sol', 'sag'])
        if kenar == 'ust': self.rect.midbottom = (random.randint(int(cam_x), int(cam_x + EKRAN_GENISLIK)), int(cam_y))
        elif kenar == 'alt': self.rect.midtop = (random.randint(int(cam_x), int(cam_x + EKRAN_GENISLIK)), int(cam_y + EKRAN_YUKSEKLIK))
        elif kenar == 'sol': self.rect.midright = (int(cam_x), random.randint(int(cam_y), int(cam_y + EKRAN_YUKSEKLIK)))
        else: self.rect.midleft = (int(cam_x + EKRAN_GENISLIK), random.randint(int(cam_y), int(cam_y + EKRAN_YUKSEKLIK)))
        self.mask = pygame.mask.from_surface(self.image)

    def update(self, oyuncu_pos):
        aci = math.atan2(oyuncu_pos[1] - self.rect.centery, oyuncu_pos[0] - self.rect.centerx)
        self.rect.x += math.cos(aci) * mevcut_yaratik_hizi
        self.rect.y += math.sin(aci) * mevcut_yaratik_hizi

        if abs(math.cos(aci)) > abs(math.sin(aci)):
            self.yon = "sag" if math.cos(aci) > 0 else "sol"
        else:
            self.yon = "on" if math.sin(aci) > 0 else "arka"
            
        self.animasyon_sayaci += 1
        if self.animasyon_sayaci >= ANIMASYON_HIZI:
            self.animasyon_sayaci = 0
            self.animasyon_indeksi = (self.animasyon_indeksi + 1) % 2
            
        self.image = kangal_gorselleri[self.yon][self.animasyon_indeksi]
        self.mask = pygame.mask.from_surface(self.image)

class ToplanabilirEsya(pygame.sprite.Sprite):
    def __init__(self, x, y, resim):
        super().__init__()
        self.image = resim
        self.rect = self.image.get_rect(center=(x, y))

class Sandik(ToplanabilirEsya):
    def __init__(self, x, y):
        super().__init__(x, y, img_sandik)

class Kayisi(ToplanabilirEsya):
    def __init__(self, x, y):
        super().__init__(x, y, img_kayisi)

class ExpParcasi(ToplanabilirEsya):
    def __init__(self, x, y):
        super().__init__(x, y, img_exp)

class Satici(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = img_satici_kapali
        self.rect = self.image.get_rect(center=(x, y))
        self.mask = pygame.mask.from_surface(self.image)
        self.aktif_mi = False

    def update(self, oyuncu_pos):
        mesafe = math.hypot(oyuncu_pos[0] - self.rect.centerx, oyuncu_pos[1] - self.rect.centery)
        if mesafe < 300:
            if not self.aktif_mi:
                self.image = img_satici_acik
                self.aktif_mi = True
        else:
            if self.aktif_mi:
                self.image = img_satici_kapali
                self.aktif_mi = False

# --- FONKSİYONLAR ---
def yazi_yaz(text, font, renk, x, y, merkez=True):
    golge = font.render(text, True, SIYAH)
    yazi = font.render(text, True, renk)
    if merkez:
        rect = yazi.get_rect(center=(x, y))
        ekran.blit(golge, (rect.x + 2, rect.y + 2))
        ekran.blit(yazi, rect)
    else:
        ekran.blit(golge, (x + 2, y + 2))
        ekran.blit(yazi, (x, y))

def buton_ciz(text, x, y, w, h, renk_aktif, renk_pasif, action=None):
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()
    
    if x < mouse[0] < x + w and y < mouse[1] < y + h:
        pygame.draw.rect(ekran, renk_aktif, (x, y, w, h), border_radius=10)
        pygame.draw.rect(ekran, SIYAH, (x, y, w, h), 3, border_radius=10)
        if click[0] == 1 and action is not None:
            pygame.time.delay(150) 
            return action
    else:
        pygame.draw.rect(ekran, renk_pasif, (x, y, w, h), border_radius=10)
        pygame.draw.rect(ekran, SIYAH, (x, y, w, h), 3, border_radius=10)

    # Butonlar için font_kucuk (pixel1.ttf) kullanılıyor
    yazi_yaz(text, font_kucuk, BEYAZ, x + w/2, y + h/2) 
    return None

def bar_ciz(ekran, x, y, genislik, yukseklik, maks_deger, mevcut_deger, on_renk, arka_renk):
    oran = max(0, mevcut_deger) / maks_deger
    dolu_genislik = int(genislik * oran)
    pygame.draw.rect(ekran, arka_renk, (x, y, genislik, yukseklik), border_radius=5)
    if dolu_genislik > 0:
        pygame.draw.rect(ekran, on_renk, (x, y, dolu_genislik, yukseklik), border_radius=5)
    pygame.draw.rect(ekran, SIYAH, (x, y, genislik, yukseklik), 2, border_radius=5)

def arayuz_ciz(su_an):
    yazi_yaz(f"Skor: {skor}", font_oyun_skor, BEYAZ, 20, 20, False)
    yazi_yaz(f"EXP: {oyuncu.exp}", font_oyun_skor, BEYAZ, 20, 60, False)
    
    if boss_geldi_mi:
        for b in boss_grubu:
            bar_genislik_boss = 800
            bar_x_boss = (EKRAN_GENISLIK / 2) - (bar_genislik_boss / 2)
            bar_ciz(ekran, bar_x_boss, 30, bar_genislik_boss, 30, b.maks_can, b.can, MOR, GRI)
            yazi_yaz(f"SIVAS'IN SEFIRI - {int(b.can)}/{b.maks_can}", font_oyun_skor, BEYAZ, EKRAN_GENISLIK / 2, 45, True)

    bar_genislik = 500
    bar_yukseklik = 35
    bar_x = (EKRAN_GENISLIK / 2) - (bar_genislik / 2)
    
    kalkan_y = EKRAN_YUKSEKLIK - 160
    bar_ciz(ekran, bar_x, kalkan_y, bar_genislik, bar_yukseklik, oyuncu.maks_kalkan, oyuncu.kalkan, MAVI, GRI)
    yazi_yaz(f"{int(oyuncu.kalkan)} / {oyuncu.maks_kalkan}", font_debug, BEYAZ, EKRAN_GENISLIK / 2, kalkan_y + (bar_yukseklik / 2), True)

    can_y = EKRAN_YUKSEKLIK - 120
    bar_ciz(ekran, bar_x, can_y, bar_genislik, bar_yukseklik, oyuncu.maks_can, oyuncu.can, KIRMIZI, GRI)
    yazi_yaz(f"{int(oyuncu.can)} / {oyuncu.maks_can}", font_debug, BEYAZ, EKRAN_GENISLIK / 2, can_y + (bar_yukseklik / 2), True)

    stat_y = EKRAN_YUKSEKLIK - 70 
    statlar = [
        (icon_hasar, f": {oyuncu.hasar}"),
        (icon_saldiri, f": {oyuncu.saldiri_hizi:.1f}"),
        (icon_kritik, f": %{oyuncu.kritik_sansi}"),
        (icon_hiz, f": {oyuncu.hareket_hizi:.1f}") 
    ]

    toplam_genislik = 0
    for icon, text in statlar:
        toplam_genislik += icon.get_width() + 5 + font_oyun_stat.size(text)[0] + 40 
    toplam_genislik -= 40 
    
    start_x = (EKRAN_GENISLIK - toplam_genislik) / 2
    
    for icon, text in statlar:
        ekran.blit(icon, (start_x, stat_y))
        yazi_y = stat_y + (icon.get_height() / 2) - (font_oyun_stat.get_height() / 2)
        yazi_yaz(text, font_oyun_stat, BEYAZ, start_x + icon.get_width() + 5, yazi_y, False) 
        start_x += icon.get_width() + 5 + font_oyun_stat.size(text)[0] + 40

    bomba_icon_x = (EKRAN_GENISLIK - toplam_genislik) / 2 - 100
    ekran.blit(icon_bomba, (bomba_icon_x, stat_y - 5)) 
    
    gecen_sure = su_an - oyuncu.son_bomba_zamani
    if gecen_sure < oyuncu.bomba_bekleme_suresi:
        kalan_saniye = (oyuncu.bomba_bekleme_suresi - gecen_sure) / 1000.0
        overlay = pygame.Surface((icon_bomba.get_width(), icon_bomba.get_height()), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180)) 
        ekran.blit(overlay, (bomba_icon_x, stat_y - 5))
        yazi_x = bomba_icon_x + (icon_bomba.get_width() / 2)
        yazi_y = (stat_y - 5) + (icon_bomba.get_height() / 2)
        yazi_yaz(f"{kalan_saniye:.1f}", font_debug, BEYAZ, yazi_x, yazi_y, True)

def sonuclari_ciz():
    global oyun_durumu, calisiyor
    if oyun_bitti:
        overlay = pygame.Surface((EKRAN_GENISLIK * 2, EKRAN_YUKSEKLIK * 2))
        overlay.set_alpha(150)
        overlay.fill(SIYAH)
        ekran.blit(overlay, (0,0))
        yazi_yaz("KANGALLAR SENI YAKALADI!", font_buyuk, KIRMIZI, EKRAN_GENISLIK/2, EKRAN_YUKSEKLIK/2 - 50)
        if buton_ciz("MENUYE DON", EKRAN_GENISLIK/2 - 150, EKRAN_GENISLIK/2 + 50, 300, 60, SIYAH, GRI, "menu") == "menu":
            oyun_durumu = "MENU"
            if muzik_acik:
                pygame.mixer.music.play(-1)
                
    elif oyun_kazanildi:
        overlay = pygame.Surface((EKRAN_GENISLIK * 2, EKRAN_YUKSEKLIK * 2))
        overlay.set_alpha(200)
        overlay.fill(KOYU_YESIL)
        ekran.blit(overlay, (0,0))
        yazi_yaz("TEBRIKLER! SIVAS'IN SEFIRI'NI INDIRDIN!", font_buyuk, BEYAZ, EKRAN_GENISLIK/2, EKRAN_YUKSEKLIK/2 - 50)
        if buton_ciz("MENUYE DON", EKRAN_GENISLIK/2 - 150, EKRAN_GENISLIK/2 + 50, 300, 60, SIYAH, BEYAZ, "menu") == "menu":
            oyun_durumu = "MENU"
            if muzik_acik:
                pygame.mixer.music.play(-1)

def olaylari_isle():
    global calisiyor, oyun_durumu, muzik_acik
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            calisiyor = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if oyun_durumu == "OYUN": 
                    oyun_durumu = "MENU"
                    if muzik_acik:
                        pygame.mixer.music.play(-1)
                elif oyun_durumu == "MARKET":
                    oyun_durumu = "OYUN"
                elif oyun_durumu == "MENU": calisiyor = False 
                else: oyun_durumu = "MENU"

def menuleri_ciz():
    global oyun_durumu, calisiyor, ses_acik, muzik_acik
    if oyun_durumu == "MENU":
        if img_anamenu and anamenu_rect: ekran.blit(img_anamenu, anamenu_rect)
        else: ekran.fill(BEYAZ)

        bx = EKRAN_GENISLIK - 350
        by = 350
        
        if resimli_buton_ciz(img_btn_oyun, bx, by, "basla") == "basla": oyunu_sifirla()
        if resimli_buton_ciz(img_btn_ayarlar, bx, by + 120, "ayarlar") == "ayarlar": oyun_durumu = "AYARLAR"
        if resimli_buton_ciz(img_btn_gelistiriciler, bx, by + 240, "gelistirici") == "gelistirici": oyun_durumu = "GELISTIRICILER"
        if resimli_buton_ciz(img_btn_cikis, bx, by + 360, "cikis") == "cikis": calisiyor = False
        
    elif oyun_durumu == "AYARLAR":
        ekran.fill(BEYAZ) 
        yazi_yaz("AYARLAR", font_orta, SIYAH, EKRAN_GENISLIK/2, 200)
        durum_ses = "AÇIK" if ses_acik else "KAPALI"
        renk_ses = YESIL if ses_acik else KIRMIZI
        durum_muzik = "AÇIK" if muzik_acik else "KAPALI"
        renk_muzik = YESIL if muzik_acik else KIRMIZI

        if buton_ciz(f"SES EFEKTLERİ: {durum_ses}", EKRAN_GENISLIK/2 - 200, 400, 400, 60, renk_ses, renk_ses, "ses_toggle") == "ses_toggle": ses_acik = not ses_acik
        if buton_ciz(f"MÜZİK: {durum_muzik}", EKRAN_GENISLIK/2 - 200, 500, 400, 60, renk_muzik, renk_muzik, "muzik_toggle") == "muzik_toggle":
            muzik_acik = not muzik_acik
            if muzik_acik:
                pygame.mixer.music.unpause()
                if not pygame.mixer.music.get_busy(): 
                    try: pygame.mixer.music.play(-1)
                    except: pass
            else: pygame.mixer.music.pause()
        if buton_ciz("GERİ DÖN", EKRAN_GENISLIK/2 - 150, 700, 300, 60, GRI, ACIK_GRI, "geri") == "geri": oyun_durumu = "MENU"

    elif oyun_durumu == "GELISTIRICILER":
        ekran.fill(BEYAZ)
        yazi_yaz("GELİŞTİRİCİLER", font_orta, SIYAH, EKRAN_GENISLIK/2, 200)
        yazi_yaz("Yapımcı: Atagün Körükmez", font_oyun_stat, SIYAH, EKRAN_GENISLIK/2, 400)
        yazi_yaz("Tasarım & Kodlama: Atagün Körükmez", font_oyun_stat, SIYAH, EKRAN_GENISLIK/2, 450)
        yazi_yaz("Mutant Sivas Kangalları: Sivas Yaylaları", font_oyun_stat, SIYAH, EKRAN_GENISLIK/2, 500)
        if buton_ciz("GERİ DÖN", EKRAN_GENISLIK/2 - 150, 700, 300, 60, GRI, ACIK_GRI, "geri") == "geri": oyun_durumu = "MENU"

def coklu_satir_yaz(text, font, renk, x, y, merkez=True):
    satirlar = text.split('\n')
    toplam_h = len(satirlar) * font.get_linesize()
    baslangic_y = y - (toplam_h / 2) if merkez else y
    for i, satir in enumerate(satirlar):
        yazi_yaz(satir, font, renk, x, baslangic_y + i * font.get_linesize(), merkez)

market_esya_havuzu = [
    {
        "ad": "Okunmuş Zurna\nDürüm",
        "aciklama": "Olası yan etkileri\ngidermek için\nanneanem\ntarafından okundu.",
        "ozellikler": "+10 Hasar\n+30 Kritik Şansı",
        "fiyat": 2,
        "gorsel_adi": "esya_okunmus_zurna.png",
        "etki_hasar": 10,
        "etki_kritik": 30
    }
]

mevcut_market_esyalari = []

def market_esyalari_yenile():
    global mevcut_market_esyalari
    mevcut_market_esyalari = []
    if market_esya_havuzu:
        for _ in range(3):
            mevcut_market_esyalari.append(random.choice(market_esya_havuzu))

def market_menusu_ciz():
    global oyun_durumu, arkaplan_blur, mevcut_market_esyalari
    
    if not mevcut_market_esyalari:
        market_esyalari_yenile()
        
    if arkaplan_blur:
        ekran.blit(arkaplan_blur, (0, 0))
    else:
        overlay = pygame.Surface((EKRAN_GENISLIK, EKRAN_YUKSEKLIK), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200)) 
        ekran.blit(overlay, (0, 0))
    
    yazi_yaz("Satıcının Marketi", font_buyuk, SARI, EKRAN_GENISLIK / 2, 80)
    yazi_yaz(f"Mevcut EXP: {oyuncu.exp}", font_orta, MAVI, EKRAN_GENISLIK / 2, 140)
    
    slot_genislik = 360
    slot_yukseklik = 350
    baslangic_x = (EKRAN_GENISLIK - (3 * slot_genislik + 2 * 50)) / 2
    y_pos = 200
    
    for i in range(3):
        x_pos = baslangic_x + i * (slot_genislik + 50)
        esya = mevcut_market_esyalari[i] if i < len(mevcut_market_esyalari) else None
        
        pygame.draw.rect(ekran, GRI, (x_pos, y_pos, slot_genislik, slot_yukseklik), border_radius=15)
        pygame.draw.rect(ekran, BEYAZ, (x_pos, y_pos, slot_genislik, slot_yukseklik), 3, border_radius=15)
        
        if esya:
            try:
                img = pygame.image.load(esya["gorsel_adi"]).convert_alpha()
                img = pygame.transform.scale(img, (100, 100))
                ekran.blit(img, (x_pos + 15, y_pos + 15))
            except:
                pygame.draw.rect(ekran, SARI, (x_pos + 15, y_pos + 15, 100, 100))
                
            kutu_x = x_pos + 130
            kutu_y = y_pos + 15
            kutu_w = slot_genislik - 145
            kutu_h = 240
            pygame.draw.rect(ekran, (80, 80, 80), (kutu_x, kutu_y, kutu_w, kutu_h), border_radius=10)
            pygame.draw.rect(ekran, SIYAH, (kutu_x, kutu_y, kutu_w, kutu_h), 2, border_radius=10)
            
            coklu_satir_yaz(esya["ad"], font_debug, SARI, kutu_x + kutu_w/2, kutu_y + 30, True)
            coklu_satir_yaz(esya["aciklama"], font_debug, BEYAZ, kutu_x + kutu_w/2, kutu_y + 110, True)
            coklu_satir_yaz(esya["ozellikler"], font_debug, YESIL, kutu_x + kutu_w/2, kutu_y + 200, True)
            
            btn_w, btn_h = 200, 50
            btn_x = x_pos + (slot_genislik - btn_w) / 2
            btn_y = y_pos + slot_yukseklik - btn_h - 20
            
            if oyuncu.exp >= esya["fiyat"]:
                renk_aktif, renk_pasif = YESIL, KOYU_YESIL
            else:
                renk_aktif, renk_pasif = GRI, ACIK_GRI
            
            buton_action = buton_ciz(f"SATIN AL ({esya['fiyat']} EXP)", btn_x, btn_y, btn_w, btn_h, renk_aktif, renk_pasif, f"satin_al_{i}")
            if buton_action == f"satin_al_{i}" and oyuncu.exp >= esya["fiyat"]:
                oyuncu.exp -= esya["fiyat"]
                oyuncu.hasar += esya.get("etki_hasar", 0)
                oyuncu.kritik_sansi = min(100, oyuncu.kritik_sansi + esya.get("etki_kritik", 0))
                mevcut_market_esyalari[i] = None
        else:
            yazi_yaz("SATILDI", font_kucuk, (200, 200, 200), x_pos + slot_genislik/2, y_pos + slot_yukseklik/2)
            
    bx = EKRAN_GENISLIK / 2
    if buton_ciz("YENİLE", bx - 350, 600, 300, 80, SARI, (180, 150, 0), "degisim") == "degisim":
        market_esyalari_yenile()
        
    if buton_ciz("ÇIKIŞ", bx + 50, 600, 300, 80, KIRMIZI, KOYU_KIRMIZI, "cikis") == "cikis":
        oyun_durumu = "OYUN"

def oyun_mantigini_isle(su_an):
    global kamera_x, kamera_y, skor, boss_geldi_mi, hizlanma_sayaci, sayac
    global mevcut_yaratik_hizi, spawn_suresi, sandik_sayaci, kayisi_sayaci, oyun_kazanildi, oyun_bitti, oyun_durumu

    oyuncu.update()
    mermiler.update()
    yaratiklar.update(oyuncu.rect.center)
    efektler.update() 
    boss_grubu.update(oyuncu.rect.center) 
    boss_yetenekleri.update() 
    saticilar.update(oyuncu.rect.center)
    
    kamera_x = oyuncu.rect.centerx - EKRAN_GENISLIK // 2
    kamera_y = oyuncu.rect.centery - EKRAN_YUKSEKLIK // 2
    
    if kamera_x < 0: kamera_x = 0
    if kamera_x > HARITA_GENISLIK - EKRAN_GENISLIK: kamera_x = HARITA_GENISLIK - EKRAN_GENISLIK
    if kamera_y < 0: kamera_y = 0
    if kamera_y > HARITA_YUKSEKLIK - EKRAN_YUKSEKLIK: kamera_y = HARITA_YUKSEKLIK - EKRAN_YUKSEKLIK

    # -- MOUSE TIKLAMALARI --
    mouse_tuslar = pygame.mouse.get_pressed()
    
    bekleme_suresi = 1000 / oyuncu.saldiri_hizi 
    if mouse_tuslar[0] and su_an - oyuncu.son_ates_zamani > bekleme_suresi:
        oyuncu.son_ates_zamani = su_an
        mx, my = pygame.mouse.get_pos()
        dunya_mx = mx + kamera_x
        dunya_my = my + kamera_y
        is_crit = random.randint(1, 100) <= oyuncu.kritik_sansi
        verilecek_hasar = oyuncu.hasar * 2 if is_crit else oyuncu.hasar
        
        mermi = Mermi(oyuncu.rect.centerx, oyuncu.rect.centery, dunya_mx, dunya_my, verilecek_hasar, is_crit)
        tum_sprite_grubu.add(mermi)
        mermiler.add(mermi)
        if ses_acik and ses_ates: ses_ates.play()

    if mouse_tuslar[2]: 
        if su_an - oyuncu.son_bomba_zamani >= oyuncu.bomba_bekleme_suresi:
            mx, my = pygame.mouse.get_pos()
            dunya_mx = mx + kamera_x
            dunya_my = my + kamera_y
            
            mesafe = math.hypot(dunya_mx - oyuncu.rect.centerx, dunya_my - oyuncu.rect.centery)
            if mesafe > oyuncu.bomba_menzili:
                aci = math.atan2(dunya_my - oyuncu.rect.centery, dunya_mx - oyuncu.rect.centerx)
                hedef_x = oyuncu.rect.centerx + math.cos(aci) * oyuncu.bomba_menzili
                hedef_y = oyuncu.rect.centery + math.sin(aci) * oyuncu.bomba_menzili
            else:
                hedef_x = dunya_mx
                hedef_y = dunya_my

            oyuncu.son_bomba_zamani = su_an
            if ses_acik and ses_patlama: ses_patlama.play()
            
            patlama = Patlama(hedef_x, hedef_y, oyuncu.bomba_yaricapi)
            tum_sprite_grubu.add(patlama)
            efektler.add(patlama)

            for yaratik in yaratiklar:
                mesafe_yaratik = math.hypot(hedef_x - yaratik.rect.centerx, hedef_y - yaratik.rect.centery)
                if mesafe_yaratik <= oyuncu.bomba_yaricapi:
                    yaratik.can -= oyuncu.bomba_hasari
                    kayan_yazilar.append({"metin": str(oyuncu.bomba_hasari), "x": yaratik.rect.centerx, "y": yaratik.rect.top, "sayac": 45, "renk": SARI})
                    if yaratik.can <= 0:
                        yeni_exp = ExpParcasi(yaratik.rect.centerx, yaratik.rect.centery)
                        tum_sprite_grubu.add(yeni_exp)
                        exp_parcalari.add(yeni_exp)
                        yaratik.kill()
                        skor += 1
                        
            for b in boss_grubu:
                mesafe_boss = math.hypot(hedef_x - b.rect.centerx, hedef_y - b.rect.centery)
                if mesafe_boss <= oyuncu.bomba_yaricapi + (b.boyut/2):
                    b.can -= oyuncu.bomba_hasari
                    kayan_yazilar.append({"metin": str(oyuncu.bomba_hasari), "x": b.rect.centerx, "y": b.rect.top, "sayac": 45, "renk": SARI})
                    if b.can <= 0:
                        b.kill()
                        oyun_kazanildi = True

    # --- BOSS ÇAĞIRMA MANTIĞI ---
    if skor >= 100 and not boss_geldi_mi:
        boss_geldi_mi = True
        for yrt in yaratiklar: yrt.kill()
        boss = Boss(kamera_x, kamera_y)
        tum_sprite_grubu.add(boss)
        boss_grubu.add(boss)

    if not boss_geldi_mi:
        hizlanma_sayaci += 1
        if hizlanma_sayaci >= 600:
            mevcut_yaratik_hizi += 0.2
            hizlanma_sayaci = 0
            if mevcut_yaratik_hizi > 8.0: mevcut_yaratik_hizi = 8.0

        sayac += 1
        if sayac >= spawn_suresi:
            yeni_yaratik = Yaratik(kamera_x, kamera_y)
            tum_sprite_grubu.add(yeni_yaratik)
            yaratiklar.add(yeni_yaratik)
            sayac = 0
            if spawn_suresi > 15: spawn_suresi -= 0.15

    # --- SANDIK ---
    sandik_sayaci += 1
    if sandik_sayaci >= 600:
        if len(sandiklar) < 5: 
            rx = random.randint(100, HARITA_GENISLIK - 100)
            ry = random.randint(100, HARITA_YUKSEKLIK - 100)
            yeni_sandik = Sandik(rx, ry)
            tum_sprite_grubu.add(yeni_sandik)
            sandiklar.add(yeni_sandik)
        sandik_sayaci = 0

    alinan_sandiklar = pygame.sprite.spritecollide(oyuncu, sandiklar, True)
    for sandik in alinan_sandiklar:
        if ses_acik and ses_sandik: ses_sandik.play()
        stat_secimi = random.randint(1, 4)
        if stat_secimi == 1:
            artis = random.randint(2, 5)
            oyuncu.hasar += artis
            mesaj = f"+{artis} Hasar!"
            renk = KOYU_KIRMIZI
        elif stat_secimi == 2:
            artis = round(random.uniform(0.1, 0.3), 1)
            oyuncu.saldiri_hizi += artis
            mesaj = f"+{artis} Saldiri Hizi!"
            renk = SARI
        elif stat_secimi == 3:
            artis = random.randint(1, 3)
            oyuncu.kritik_sansi = min(100, oyuncu.kritik_sansi + artis) 
            mesaj = f"+%{artis} Kritik Sansi!"
            renk = MAVI
        else:
            artis = round(random.uniform(0.2, 0.5), 1)
            oyuncu.hareket_hizi = min(15, oyuncu.hareket_hizi + artis)
            mesaj = f"+{artis} Hareket Hizi!"
            renk = YESIL
        
        kayan_yazilar.append({"metin": mesaj, "x": sandik.rect.centerx, "y": sandik.rect.top, "sayac": 90, "renk": renk})

    # --- KAYISI SPAWN ---
    kayisi_sayaci += 1
    if kayisi_sayaci >= 900:
        if len(kayisilar) < 10: 
            rx = random.randint(100, HARITA_GENISLIK - 100)
            ry = random.randint(100, HARITA_YUKSEKLIK - 100)
            yeni_kayisi = Kayisi(rx, ry)
            tum_sprite_grubu.add(yeni_kayisi)
            kayisilar.add(yeni_kayisi)
        kayisi_sayaci = 0

    toplanan_kayisilar = pygame.sprite.spritecollide(oyuncu, kayisilar, True)
    if toplanan_kayisilar:
        if ses_acik and ses_kayisi:
            ses_kayisi.play()
        
        for kayisi in toplanan_kayisilar:
            oyuncu.can = min(oyuncu.maks_can, oyuncu.can + 5)
            kayan_yazilar.append({"metin": "+5 Can", "x": kayisi.rect.centerx, "y": kayisi.rect.top, "sayac": 90, "renk": YESIL})

    # --- EXP TOPLAMA ---
    toplanan_expler = pygame.sprite.spritecollide(oyuncu, exp_parcalari, True)
    if toplanan_expler:
        for exp_parcasi in toplanan_expler:
            oyuncu.exp += 10
            kayan_yazilar.append({"metin": "+10 EXP", "x": exp_parcasi.rect.centerx, "y": exp_parcasi.rect.top, "sayac": 60, "renk": MAVI})

    # --- MERMİ ÇARPIŞMALARI ---
    vuruslar = pygame.sprite.groupcollide(yaratiklar, mermiler, False, True)
    for yaratik, vuran_mermiler in vuruslar.items():
        for m in vuran_mermiler:
            yaratik.can -= m.hasar
            renk = MAVI if m.is_crit else SARI
            kayan_yazilar.append({"metin": str(m.hasar), "x": yaratik.rect.centerx, "y": yaratik.rect.top, "sayac": 45, "renk": renk})
            if yaratik.can <= 0:
                yeni_exp = ExpParcasi(yaratik.rect.centerx, yaratik.rect.centery)
                tum_sprite_grubu.add(yeni_exp)
                exp_parcalari.add(yeni_exp)
                yaratik.kill()
                skor += 1
                break 
                
    if boss_geldi_mi:
        vuruslar_boss = pygame.sprite.groupcollide(boss_grubu, mermiler, False, True)
        for b, vuran_mermiler in vuruslar_boss.items():
            for m in vuran_mermiler:
                b.can -= m.hasar
                renk = MAVI if m.is_crit else SARI
                kayan_yazilar.append({"metin": str(m.hasar), "x": b.rect.centerx, "y": b.rect.top, "sayac": 45, "renk": renk})
                if b.can <= 0:
                    b.kill()
                    oyun_kazanildi = True 

    # --- OYUNCU HASAR ALMA ---
    temas_edenler = pygame.sprite.spritecollide(oyuncu, yaratiklar, False, pygame.sprite.collide_mask)
    if temas_edenler:
        oyuncu.hasar_al(20) 
        if oyuncu.can <= 0:
            if ses_acik and ses_olum: ses_olum.play()
            oyun_bitti = True
            
    if boss_geldi_mi:
        temas_boss = pygame.sprite.spritecollide(oyuncu, boss_grubu, False, pygame.sprite.collide_mask)
        if temas_boss:
            oyuncu.hasar_al(40)
            if oyuncu.can <= 0:
                if ses_acik and ses_olum: ses_olum.play()
                oyun_bitti = True

    for lazer in boss_yetenekleri:
        if lazer.asama == "saldiri" and not lazer.hasar_verdi_mi:
            if pygame.sprite.collide_mask(oyuncu, lazer):
                oyuncu.hasar_al(75) 
                lazer.hasar_verdi_mi = True
                if oyuncu.can <= 0:
                    if ses_acik and ses_olum: ses_olum.play()
                    oyun_bitti = True

    for satici in saticilar:
        if pygame.sprite.collide_mask(oyuncu, satici):
            oyun_durumu = "MARKET"
            oyuncu.rect.x -= (oyuncu.hareket_hizi * 5 if oyuncu.yon == "sag" else -oyuncu.hareket_hizi * 5 if oyuncu.yon == "sol" else 0)
            oyuncu.rect.y -= (oyuncu.hareket_hizi * 5 if oyuncu.yon == "on" else -oyuncu.hareket_hizi * 5 if oyuncu.yon == "arka" else 40)
            
            global arkaplan_blur
            oyun_ekranini_ciz(su_an)
            boyut = ekran.get_size()
            try:
                arkaplan_blur = pygame.transform.box_blur(ekran, 15)
            except AttributeError:
                kucuk = pygame.transform.smoothscale(ekran, (boyut[0]//15, boyut[1]//15))
                arkaplan_blur = pygame.transform.smoothscale(kucuk, boyut)
            karartma = pygame.Surface(boyut, pygame.SRCALPHA)
            karartma.fill((0, 0, 0, 80))
            arkaplan_blur.blit(karartma, (0, 0))

def oyun_ekranini_ciz(su_an):
    ekran.fill(SIYAH) 
    ekran.blit(img_zemin, (-kamera_x, -kamera_y))
    
    oyuncu_ekran_x = oyuncu.rect.centerx - kamera_x
    oyuncu_ekran_y = oyuncu.rect.centery - kamera_y
    menzil_yuzeyi = pygame.Surface((oyuncu.bomba_menzili * 2, oyuncu.bomba_menzili * 2), pygame.SRCALPHA)
    cember_renk = (0, 255, 0, 60) if (su_an - oyuncu.son_bomba_zamani) >= oyuncu.bomba_bekleme_suresi else (150, 150, 150, 30)
    pygame.draw.circle(menzil_yuzeyi, cember_renk, (oyuncu.bomba_menzili, oyuncu.bomba_menzili), oyuncu.bomba_menzili, 2)
    ekran.blit(menzil_yuzeyi, (oyuncu_ekran_x - oyuncu.bomba_menzili, oyuncu_ekran_y - oyuncu.bomba_menzili))

    for sprite in tum_sprite_grubu:
        ekran.blit(sprite.image, (sprite.rect.x - kamera_x, sprite.rect.y - kamera_y))
        if isinstance(sprite, Yaratik):
            bar_genislik = 50
            bar_yukseklik = 8
            bar_x = (sprite.rect.centerx - kamera_x) - (bar_genislik / 2)
            bar_y = (sprite.rect.top - kamera_y) - 15
            bar_ciz(ekran, bar_x, bar_y, bar_genislik, bar_yukseklik, sprite.maks_can, sprite.can, KIRMIZI, GRI)
        elif isinstance(sprite, Satici):
            yazi_yaz("Satici", font_oyun_stat, SARI, sprite.rect.centerx - kamera_x, sprite.rect.top - kamera_y - 20, True)
    
    # --- KAYAN YAZILAR ---
    for yazi in kayan_yazilar[:]:
        yazi["y"] -= 1.5 
        yazi["sayac"] -= 1 
        ekran_x = yazi["x"] - kamera_x
        ekran_y = yazi["y"] - kamera_y
        yazi_yaz(yazi["metin"], font_kayan_yazi, yazi["renk"], ekran_x, ekran_y, True)
        if yazi["sayac"] <= 0:
            kayan_yazilar.remove(yazi) 

    # --- UI (Arayüz ve Barlar) ---
    arayuz_ciz(su_an)
    sonuclari_ciz()

def oyunu_sifirla():
    global oyuncu, mevcut_yaratik_hizi, spawn_suresi, hizlanma_sayaci, sayac, skor
    global oyun_bitti, oyun_kazanildi, oyun_durumu, sandik_sayaci, kayisi_sayaci, kayan_yazilar, boss_geldi_mi
    tum_sprite_grubu.empty()
    mermiler.empty()
    yaratiklar.empty()
    sandiklar.empty()
    kayisilar.empty()
    exp_parcalari.empty()
    efektler.empty() 
    boss_grubu.empty() 
    boss_yetenekleri.empty() 
    saticilar.empty()
    
    oyuncu = Oyuncu()
    tum_sprite_grubu.add(oyuncu)
    
    mevcut_yaratik_hizi = BASLANGIC_YARATIK_HIZI
    spawn_suresi = BASLANGIC_SPAWN_SURESI
    hizlanma_sayaci = 0
    sayac = 0
    skor = 90
    sandik_sayaci = 0
    kayisi_sayaci = 0
    kayan_yazilar = []
    
    oyun_bitti = False
    oyun_kazanildi = False
    boss_geldi_mi = False
    oyun_durumu = "OYUN"
    pygame.mixer.music.stop()
    
    global arkaplan_blur
    arkaplan_blur = None
    
    satici = Satici(random.randint(200, HARITA_GENISLIK - 200), random.randint(200, HARITA_YUKSEKLIK - 200))
    saticilar.add(satici)
    tum_sprite_grubu.add(satici)

# --- DEĞİŞKENLER ---
tum_sprite_grubu = pygame.sprite.Group()
mermiler = pygame.sprite.Group()
yaratiklar = pygame.sprite.Group()
sandiklar = pygame.sprite.Group() 
kayisilar = pygame.sprite.Group()
exp_parcalari = pygame.sprite.Group()
efektler = pygame.sprite.Group() 
boss_grubu = pygame.sprite.Group() 
boss_yetenekleri = pygame.sprite.Group() 
saticilar = pygame.sprite.Group()
oyuncu = Oyuncu() 

oyun_durumu = "MENU"
calisiyor = True

sandik_sayaci = 0
kayisi_sayaci = 0
kayan_yazilar = [] 
boss_geldi_mi = False
oyun_bitti = False
oyun_kazanildi = False
arkaplan_blur = None

# --- ANA DÖNGÜ ---
while calisiyor:
    saat.tick(FPS)
    su_an = pygame.time.get_ticks() 
    
    olaylari_isle()

    # ----------------------------------------------------------------
    # MENÜ EKRANLARI
    # ----------------------------------------------------------------
    if oyun_durumu in ["MENU", "AYARLAR", "GELISTIRICILER"]:
        menuleri_ciz()

    # ----------------------------------------------------------------
    # OYUN EKRANI
    # ----------------------------------------------------------------
    elif oyun_durumu == "OYUN":
        if not oyun_bitti and not oyun_kazanildi:
            oyun_mantigini_isle(su_an)

        oyun_ekranini_ciz(su_an)

    elif oyun_durumu == "MARKET":
        market_menusu_ciz()

    pygame.display.flip()

pygame.quit()
