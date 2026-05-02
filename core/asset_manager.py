"""
core/asset_manager.py
Tüm resim, ses ve font yüklemelerinin merkezi.
main.py'de display.init()'ten SONRA import edilmeli (convert() için ekran gerekli).
"""
import os
import pygame
import settings

# ── Yol yardımcıları ──────────────────────────────────────────────────
_BASE      = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_ASSETS    = os.path.join(_BASE, "assets")
_IMG_ROOT  = os.path.join(_ASSETS, "images")
_SND_DIR   = os.path.join(_ASSETS, "sounds")
_FNT_DIR   = os.path.join(_ASSETS, "fonts")


def img_path(subfolder: str, name: str) -> str:
    return os.path.join(_IMG_ROOT, subfolder, name)


def snd_path(name: str) -> str:
    return os.path.join(_SND_DIR, name)


def fnt_path(name: str) -> str:
    return os.path.join(_FNT_DIR, name)


# ── Font yükleme ──────────────────────────────────────────────────────
def font_yukle(dosya_adi: str, boyut: int, fallback_bold=False):
    """Özel font dosyasını yükler; bulamazsa sistem fontuna düşer."""
    try:
        return pygame.font.Font(fnt_path(dosya_adi), boyut)
    except Exception:
        print(f"UYARI: {dosya_adi} bulunamadı, varsayılan font kullanılıyor.")
        return pygame.font.SysFont("arial", boyut, bold=fallback_bold)


font_buyuk      = font_yukle("pixel1.ttf", 80, True)
font_orta       = font_yukle("pixel1.ttf", 50)
font_kucuk      = font_yukle("pixel1.ttf", 30)
font_oyun_skor  = font_yukle("pixel1.ttf", 40, True)
font_oyun_stat  = font_yukle("pixel1.ttf", 35)
font_kayan_yazi = font_yukle("pixel1.ttf", 28, True)
font_debug      = font_yukle("pixel1.ttf", 25)


# ── Resim yardımcıları ────────────────────────────────────────────────
def resim_yukle(dosya_adi: str, kategori: str, renk, boyut, yon_isareti=None):
    """Tek kare resim yükler; bulamazsa renkli yedek Surface döner."""
    try:
        img = pygame.image.load(img_path(kategori, dosya_adi)).convert_alpha()
        return pygame.transform.scale(img, boyut)
    except FileNotFoundError:
        surf = pygame.Surface(boyut)
        surf.fill(renk)
        if yon_isareti == "sag":  pygame.draw.rect(surf, settings.SIYAH, (boyut[0] - 20, 10, 20, 20))
        elif yon_isareti == "sol": pygame.draw.rect(surf, settings.SIYAH, (0, 10, 20, 20))
        elif yon_isareti == "on":  pygame.draw.rect(surf, settings.SIYAH, (10, boyut[1] - 20, 20, 20))
        elif yon_isareti == "arka":pygame.draw.rect(surf, settings.SIYAH, (10, 0, 20, 20))
        return surf


def resim_listesi_yukle(temel_isim: str, kategori: str, renk, boyut, yon_isareti):
    """2-kareli animasyon listesi yükler."""
    frames = []
    for i in range(1, 3):
        dosya_adi = f"{temel_isim}_{i}.png"
        try:
            img = pygame.image.load(img_path(kategori, dosya_adi)).convert_alpha()
            frames.append(pygame.transform.scale(img, boyut))
        except FileNotFoundError:
            surf = pygame.Surface(boyut)
            surf.fill(renk)
            if yon_isareti == "sag":  pygame.draw.rect(surf, settings.SIYAH, (boyut[0] - 20, 10, 20, 20))
            elif yon_isareti == "sol": pygame.draw.rect(surf, settings.SIYAH, (0, 10, 20, 20))
            elif yon_isareti == "on":  pygame.draw.rect(surf, settings.SIYAH, (10, boyut[1] - 20, 20, 20))
            elif yon_isareti == "arka":pygame.draw.rect(surf, settings.SIYAH, (10, 0, 20, 20))
            numara = font_debug.render(str(i), True, settings.SIYAH)
            surf.blit(numara, (boyut[0] // 2 - 5, boyut[1] // 2 - 10))
            frames.append(surf)
    return frames


def icon_yukle(dosya_adi: str, kategori: str, renk, ozel_boyut=None):
    boyut = ozel_boyut or (55, 55)
    try:
        img = pygame.image.load(img_path(kategori, dosya_adi)).convert_alpha()
        return pygame.transform.scale(img, boyut)
    except FileNotFoundError:
        surf = pygame.Surface(boyut)
        surf.fill(renk)
        pygame.draw.rect(surf, settings.SIYAH, (0, 0, boyut[0], boyut[1]), 2)
        if dosya_adi == "icon_bomba.png":
            yazi = font_debug.render("B", True, settings.SIYAH)
            surf.blit(yazi, (15, 10))
        return surf


def boss_img_yukle(boyut: int):
    """Boss görselini yükler; bulamazsa None döner."""
    try:
        img = pygame.image.load(img_path("boss", "boss.jpg")).convert_alpha()
        return pygame.transform.scale(img, (boyut, boyut))
    except Exception:
        return None


def boss_animasyonlari_yukle(boyut: int):
    """Boss için 8 kareli (4 yön x 2 kare) animasyon sözlüğünü yükler."""
    yonler = {
        "asagi":  "asagi",
        "yukari": "yukari",
        "sol":    "sola",
        "sag":    "saga"
    }

    animasyonlar = {}
    for anahtar, dosya_eki in yonler.items():
        frames = []
        for i in ["", "2"]:
            dosya_adi = f"boss_{dosya_eki}_kosu{i}.png"
            try:
                img = pygame.image.load(img_path("boss", dosya_adi)).convert_alpha()
                frames.append(pygame.transform.scale(img, (boyut, boyut)))
            except Exception:
                # Yedek: Mor bir kare
                surf = pygame.Surface((boyut, boyut))
                surf.fill(settings.MOR)
                # Üzerine yönü yazalım (debug için)
                yazi = font_debug.render(f"{anahtar}{i}", True, settings.BEYAZ)
                surf.blit(yazi, (10, 10))
                frames.append(surf)
        animasyonlar[anahtar] = frames
    return animasyonlar



def market_img_yukle(gorsel_adi: str):
    """Market slot görseli (100x100); bulamazsa None döner."""
    try:
        img = pygame.image.load(img_path("items", gorsel_adi)).convert_alpha()
        return pygame.transform.scale(img, (100, 100))
    except Exception:
        return None


# ── Ana menü görseli ──────────────────────────────────────────────────
img_anamenu  = None
anamenu_rect = None
try:
    img_anamenu  = pygame.image.load(img_path("backgrounds", "anamenu2.png")).convert()
    img_anamenu  = pygame.transform.scale(img_anamenu, (settings.EKRAN_GENISLIK, settings.EKRAN_YUKSEKLIK))
    anamenu_rect = img_anamenu.get_rect(topleft=(0, 0))
except Exception:
    img_anamenu = None


# ── Ses yükleme ───────────────────────────────────────────────────────
def _ses_yukle(dosya_adi: str, volume: float):
    try:
        s = pygame.mixer.Sound(snd_path(dosya_adi))
        s.set_volume(volume)
        return s
    except Exception:
        return None


ses_olum         = _ses_yukle("olum_sesi.mp3",              0.5)
ses_ates         = _ses_yukle("ates_sesi.mp3",              0.4)
ses_sandik       = _ses_yukle("sandik_sesi.mp3",            0.6)
ses_patlama      = _ses_yukle("patlama_sesi.mp3",           0.7)
ses_boss_yetenek = _ses_yukle("boss_yetenek.mp3",           0.6)
ses_hasar_al     = _ses_yukle("ses_karakter_hasaralma.mp3", 0.8)
ses_kayisi       = _ses_yukle("ses_kayisi.mp3",             0.8)


def muzik_baslat():
    """Ana menü müziğini başlatır."""
    try:
        pygame.mixer.music.load(snd_path("anamenu_muzik.mp3"))
        pygame.mixer.music.set_volume(0.3)
        pygame.mixer.music.play(-1)
    except Exception:
        pass


# ── Buton görselleri ──────────────────────────────────────────────────
img_btn_oyun           = resim_yukle("buton_oyun.png",         "ui", settings.YESIL,   (300, 100))
img_btn_ayarlar        = resim_yukle("buton_ayarlar.png",      "ui", settings.MAVI,    (300, 100))
img_btn_gelistiriciler = resim_yukle("buton_gelistiriciler.png","ui", settings.SARI,   (300, 100))
img_btn_cikis          = resim_yukle("buton_cikis.png",        "ui", settings.KIRMIZI, (300, 100))

# ── Item görselleri ───────────────────────────────────────────────────
try:
    img_sandik = pygame.image.load(img_path("items", "sandik.png")).convert_alpha()
    img_sandik = pygame.transform.scale(img_sandik, (60, 60))
except Exception:
    img_sandik = pygame.Surface((60, 60))
    img_sandik.fill(settings.KAHVERENGI)
    pygame.draw.rect(img_sandik, settings.SARI, (0, 25, 60, 10))
    pygame.draw.rect(img_sandik, settings.SARI, (25, 20, 10, 20))

try:
    img_kayisi = pygame.image.load(img_path("items", "kayisi.png")).convert_alpha()
    img_kayisi = pygame.transform.scale(img_kayisi, (40, 40))
except Exception:
    img_kayisi = pygame.Surface((40, 40))
    img_kayisi.fill(settings.TURUNCU)

try:
    img_exp = pygame.image.load(img_path("items", "exp_gorsel.png")).convert_alpha()
    img_exp = pygame.transform.scale(img_exp, (45, 45))
except Exception:
    img_exp = pygame.Surface((45, 45))
    img_exp.fill(settings.MAVI)

try:
    img_satici_kapali = pygame.image.load(img_path("items", "satici_kapali.png")).convert_alpha()
    img_satici_kapali = pygame.transform.scale(img_satici_kapali, (70, 100))
except Exception:
    img_satici_kapali = pygame.Surface((70, 100))
    img_satici_kapali.fill(settings.MOR)

try:
    img_satici_acik = pygame.image.load(img_path("items", "satici_acik.png")).convert_alpha()
    img_satici_acik = pygame.transform.scale(img_satici_acik, (70, 100))
except Exception:
    img_satici_acik = pygame.Surface((70, 100))
    img_satici_acik.fill(settings.SARI)

# ── Stat ikonları ─────────────────────────────────────────────────────
icon_hasar   = icon_yukle("icon_hasar.jpg",   "ui", settings.KOYU_KIRMIZI, (60, 60))
icon_saldiri = icon_yukle("icon_saldiri.png", "ui", settings.SARI,         (60, 60))
icon_kritik  = icon_yukle("icon_kritik.jpg",  "ui", settings.MAVI,         (60, 60))
icon_hiz     = icon_yukle("icon_hiz.png",     "ui", settings.YESIL,        (60, 60))
icon_bomba   = icon_yukle("icon_elbombasi.png",   "ui", settings.GRI,          (65, 65))

# ── Karakter animasyon kareleri ───────────────────────────────────────
B = settings.OYUNCU_BOYUT
karakter_gorselleri = {
    "dur": {
        "sag":  resim_yukle("dur_sag.png",    "characters", settings.KOYU_YESIL, (B, B), "sag"),
        "sol":  resim_yukle("dur_sol.png",    "characters", settings.KOYU_YESIL, (B, B), "sol"),
        "on":   resim_yukle("kos_on_2.png",   "characters", settings.KOYU_YESIL, (B, B), "on"),
        "arka": resim_yukle("kos_arka_2.png", "characters", settings.KOYU_YESIL, (B, B), "arka"),
    },
    "kos": {
        "sag":  resim_listesi_yukle("kos_sag",  "characters", settings.YESIL, (B, B), "sag"),
        "sol":  resim_listesi_yukle("kos_sol",  "characters", settings.YESIL, (B, B), "sol"),
        "on":   resim_listesi_yukle("kos_on",   "characters", settings.YESIL, (B, B), "on"),
        "arka": resim_listesi_yukle("kos_arka", "characters", settings.YESIL, (B, B), "arka"),
    },
}

KB = settings.YARATIK_BOYUT
kangal_gorselleri = {
    "sag":  resim_listesi_yukle("kangal_sag",  "characters", settings.KIRMIZI, (KB, KB), "sag"),
    "sol":  resim_listesi_yukle("kangal_sol",  "characters", settings.KIRMIZI, (KB, KB), "sol"),
    "on":   resim_listesi_yukle("kangal_on",   "characters", settings.KIRMIZI, (KB, KB), "on"),
    "arka": resim_listesi_yukle("kangal_arka", "characters", settings.KIRMIZI, (KB, KB), "arka"),
}

# ── Zemin görseli ─────────────────────────────────────────────────────
try:
    img_zemin = pygame.image.load(img_path("backgrounds", "zemin.jpg")).convert()
    img_zemin = pygame.transform.scale(img_zemin, (settings.HARITA_GENISLIK, settings.HARITA_YUKSEKLIK))
except Exception:
    img_zemin = pygame.Surface((settings.HARITA_GENISLIK, settings.HARITA_YUKSEKLIK))
    img_zemin.fill(settings.BEYAZ)
