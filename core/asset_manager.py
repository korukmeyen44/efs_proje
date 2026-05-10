"""
core/asset_manager.py
Tüm resim, ses ve font işlemleri burada. display.init() çalıştıktan
sonra am.init() çağrılmalı, aksi halde convert() hata verir.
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

# ── Global Asset Değişkenleri (init ile doldurulur) ───────────────────
font_buyuk      = None
font_orta       = None
font_kucuk      = None
font_oyun_skor  = None
font_oyun_stat  = None
font_kayan_yazi = None
font_debug      = None

img_anamenu     = None
anamenu_rect    = None
img_zemin       = None

ses_olum         = None
ses_ates         = None
ses_sandik       = None
ses_patlama      = None
ses_boss_yetenek = None
ses_hasar_al     = None
ses_kayisi       = None

img_btn_oyun           = None
img_btn_ayarlar        = None
img_btn_gelistiriciler = None
img_btn_cikis          = None

img_sandik        = None
img_kayisi        = None
img_exp           = None
img_satici_kapali = None
img_satici_acik   = None

icon_hasar   = None
icon_saldiri = None
icon_kritik  = None
icon_hiz     = None
icon_bomba   = None

karakter_gorselleri = {}
kangal_gorselleri   = {}


def img_path(subfolder: str, name: str) -> str:
    return os.path.join(_IMG_ROOT, subfolder, name)


def snd_path(name: str) -> str:
    return os.path.join(_SND_DIR, name)


def fnt_path(name: str) -> str:
    return os.path.join(_FNT_DIR, name)


# ── Yardımcı Yükleme Fonksiyonları ────────────────────────────────────
def font_yukle(dosya_adi: str, boyut: int, fallback_bold=False):
    try:
        return pygame.font.Font(fnt_path(dosya_adi), boyut)
    except Exception:
        return pygame.font.SysFont("arial", boyut, bold=fallback_bold)


def resim_yukle(dosya_adi: str, kategori: str, renk, boyut, yon_isareti=None):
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
            numara = font_debug.render(str(i), True, settings.SIYAH) if font_debug else None
            if numara: surf.blit(numara, (boyut[0] // 2 - 5, boyut[1] // 2 - 10))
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
        return surf


def boss_animasyonlari_yukle(boyut: int):
    yonler = {"asagi": "asagi", "yukari": "yukari", "sol": "sola", "sag": "saga"}
    animasyonlar = {}
    for anahtar, dosya_eki in yonler.items():
        frames = []
        for i in ["", "2"]:
            dosya_adi = f"boss_{dosya_eki}_kosu{i}.png"
            try:
                img = pygame.image.load(img_path("boss", dosya_adi)).convert_alpha()
                frames.append(pygame.transform.scale(img, (boyut, boyut)))
            except Exception:
                surf = pygame.Surface((boyut, boyut))
                surf.fill(settings.MOR)
                frames.append(surf)
        animasyonlar[anahtar] = frames
    return animasyonlar


def market_img_yukle(gorsel_adi: str):
    try:
        img = pygame.image.load(img_path("items", gorsel_adi)).convert_alpha()
        return pygame.transform.scale(img, (100, 100))
    except Exception:
        return None


def _ses_yukle(dosya_adi: str, volume: float):
    try:
        s = pygame.mixer.Sound(snd_path(dosya_adi))
        s.set_volume(volume)
        return s
    except Exception:
        return None


# ── Başlatma Fonksiyonu ──────────────────────────────────────────────
def init():
    """Tüm asset'leri yükler. Ekran zaten açık olmalı."""
    global font_buyuk, font_orta, font_kucuk, font_oyun_skor, font_oyun_stat, font_kayan_yazi, font_debug
    global img_anamenu, anamenu_rect, img_zemin
    global ses_olum, ses_ates, ses_sandik, ses_patlama, ses_boss_yetenek, ses_hasar_al, ses_kayisi
    global img_btn_oyun, img_btn_ayarlar, img_btn_gelistiriciler, img_btn_cikis
    global img_sandik, img_kayisi, img_exp, img_satici_kapali, img_satici_acik
    global icon_hasar, icon_saldiri, icon_kritik, icon_hiz, icon_bomba
    global karakter_gorselleri, kangal_gorselleri

    # Fontlar
    font_buyuk      = font_yukle("pixel1.ttf", 80, True)
    font_orta       = font_yukle("pixel1.ttf", 50)
    font_kucuk      = font_yukle("pixel1.ttf", 30)
    font_oyun_skor  = font_yukle("pixel1.ttf", 40, True)
    font_oyun_stat  = font_yukle("pixel1.ttf", 35)
    font_kayan_yazi = font_yukle("pixel1.ttf", 28, True)
    font_debug      = font_yukle("pixel1.ttf", 25)

    # Arka planlar — settings'teki güncel çözünürlüğe göre ölçekleniyor
    try:
        img_anamenu = pygame.image.load(img_path("backgrounds", "anamenu.png")).convert()
        img_anamenu = pygame.transform.scale(img_anamenu, (settings.EKRAN_GENISLIK, settings.EKRAN_YUKSEKLIK))
        anamenu_rect = img_anamenu.get_rect(topleft=(0, 0))
    except Exception:
        img_anamenu = None

    try:
        img_zemin = pygame.image.load(img_path("backgrounds", "zemin-iyi-geminisiz1.png")).convert()
        img_zemin = pygame.transform.scale(img_zemin, (settings.HARITA_GENISLIK, settings.HARITA_YUKSEKLIK))
    except Exception:
        img_zemin = pygame.Surface((settings.HARITA_GENISLIK, settings.HARITA_YUKSEKLIK))
        img_zemin.fill(settings.BEYAZ)

    # Ses efektleri
    ses_olum         = _ses_yukle("olum_sesi.mp3",              0.5)
    ses_ates         = _ses_yukle("ates_sesi.mp3",              0.4)
    ses_sandik       = _ses_yukle("sandik_sesi.mp3",            0.6)
    ses_patlama      = _ses_yukle("ses_bomba.mp3",           0.7)
    ses_boss_yetenek = _ses_yukle("boss_yetenek.mp3",           0.6)
    ses_hasar_al     = _ses_yukle("ses_karakter_hasaralma.mp3", 0.8)
    ses_kayisi       = _ses_yukle("ses_kayisi.mp3",             0.8)

    # Menü butonları
    img_btn_oyun           = resim_yukle("buton_oyun.png",          "ui", settings.YESIL,   (300, 100))
    img_btn_ayarlar        = resim_yukle("buton_ayarlar.png",       "ui", settings.MAVI,    (300, 100))
    img_btn_gelistiriciler = resim_yukle("buton_gelistiriciler.png", "ui", settings.SARI,   (300, 100))
    img_btn_cikis          = resim_yukle("buton_cikis.png",         "ui", settings.KIRMIZI, (300, 100))

    # Sandık, kayısı, EXP parçası, satıcı
    try:
        img_sandik = pygame.image.load(img_path("items", "sandik.png")).convert_alpha()
        img_sandik = pygame.transform.scale(img_sandik, (60, 60))
    except Exception:
        img_sandik = pygame.Surface((60, 60)); img_sandik.fill(settings.KAHVERENGI)

    try:
        img_kayisi = pygame.image.load(img_path("items", "kayisi.png")).convert_alpha()
        img_kayisi = pygame.transform.scale(img_kayisi, (40, 40))
    except Exception:
        img_kayisi = pygame.Surface((40, 40)); img_kayisi.fill(settings.TURUNCU)

    try:
        img_exp = pygame.image.load(img_path("items", "exp_gorsel.png")).convert_alpha()
        img_exp = pygame.transform.scale(img_exp, (45, 45))
    except Exception:
        img_exp = pygame.Surface((45, 45)); img_exp.fill(settings.MAVI)

    try:
        img_satici_kapali = pygame.image.load(img_path("items", "satici_kapali.png")).convert_alpha()
        img_satici_kapali = pygame.transform.scale(img_satici_kapali, (70, 100))
    except Exception:
        img_satici_kapali = pygame.Surface((70, 100)); img_satici_kapali.fill(settings.MOR)

    try:
        img_satici_acik = pygame.image.load(img_path("items", "satici_acik.png")).convert_alpha()
        img_satici_acik = pygame.transform.scale(img_satici_acik, (70, 100))
    except Exception:
        img_satici_acik = pygame.Surface((70, 100)); img_satici_acik.fill(settings.SARI)

    # HUD'daki stat ikonları
    icon_hasar   = icon_yukle("icon_hasar.jpg",     "ui", settings.KOYU_KIRMIZI, (60, 60))
    icon_saldiri = icon_yukle("icon_saldiri.png",   "ui", settings.SARI,         (60, 60))
    icon_kritik  = icon_yukle("icon_kritik.jpg",    "ui", settings.MAVI,         (60, 60))
    icon_hiz     = icon_yukle("icon_hiz.png",       "ui", settings.YESIL,        (60, 60))
    icon_bomba   = icon_yukle("icon_elbombasi.png", "ui", settings.GRI,          (65, 65))

    # Karakter ve düşman animasyon kareleri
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


def muzik_baslat():
    try:
        pygame.mixer.music.load(snd_path("anamenu_muzik.mp3"))
        pygame.mixer.music.set_volume(0.3)
        pygame.mixer.music.play(-1)
    except Exception:
        pass
