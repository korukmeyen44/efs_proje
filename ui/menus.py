"""
ui/menus.py
Menü, ayarlar, geliştiriciler, market ve sonuç ekranları.
"""
import pygame
import random
from core import display
import settings
import core.asset_manager as am
from ui.widgets import yazi_yaz, coklu_satir_yaz, buton_ciz, resimli_buton_ciz

# ── Market veri havuzu ────────────────────────────────────────────────
MARKET_ESYA_HAVUZU = [
    {
        "ad":          "Okunmuş Zurna\nDürüm",
        "aciklama":    "Olası yan etkileri\ngidermek için\nanneanem\ntarafından okundu.",
        "ozellikler":  "+10 Hasar\n+30 Kritik Şansı",
        "fiyat":       2,
        "gorsel_adi":  "esya_okunmus_zurna.png",
        "etki_hasar":  10,
        "etki_kritik": 30,
    }
]

mevcut_market_esyalari: list = []


def market_esyalari_yenile():
    global mevcut_market_esyalari
    mevcut_market_esyalari = (
        [random.choice(MARKET_ESYA_HAVUZU) for _ in range(3)] if MARKET_ESYA_HAVUZU else []
    )


# ── Menüler ───────────────────────────────────────────────────────────
def menuleri_ciz(state):
    durum = state.oyun_durumu

    if durum == "MENU":
        if am.img_anamenu and am.anamenu_rect:
            display.ekran.blit(am.img_anamenu, am.anamenu_rect)
        else:
            display.ekran.fill(settings.BEYAZ)

        bx = settings.EKRAN_GENISLIK - 350
        by = 350

        if resimli_buton_ciz(state, am.img_btn_oyun,           bx, by,       "basla")       == "basla":       state.istenen_eylem = "sifirla"
        if resimli_buton_ciz(state, am.img_btn_ayarlar,         bx, by + 120, "ayarlar")     == "ayarlar":     state.oyun_durumu = "AYARLAR"
        if resimli_buton_ciz(state, am.img_btn_gelistiriciler,  bx, by + 240, "gelistirici") == "gelistirici": state.oyun_durumu = "GELISTIRICILER"
        if resimli_buton_ciz(state, am.img_btn_cikis,           bx, by + 360, "cikis")       == "cikis":       state.calisiyor = False

    elif durum == "AYARLAR":
        display.ekran.fill(settings.BEYAZ)
        yazi_yaz("AYARLAR", am.font_orta, settings.SIYAH, settings.EKRAN_GENISLIK / 2, 200)

        durum_ses   = "AÇIK"   if state.ses_acik   else "KAPALI"
        renk_ses    = settings.YESIL   if state.ses_acik   else settings.KIRMIZI
        durum_muzik = "AÇIK"   if state.muzik_acik else "KAPALI"
        renk_muzik  = settings.YESIL   if state.muzik_acik else settings.KIRMIZI

        if buton_ciz(state, f"SES EFEKTLERİ: {durum_ses}",
                     settings.EKRAN_GENISLIK / 2 - 200, 400, 400, 60,
                     renk_ses, renk_ses, "ses_toggle") == "ses_toggle":
            state.ses_acik = not state.ses_acik

        if buton_ciz(state, f"MÜZİK: {durum_muzik}",
                     settings.EKRAN_GENISLIK / 2 - 200, 500, 400, 60,
                     renk_muzik, renk_muzik, "muzik_toggle") == "muzik_toggle":
            state.muzik_acik = not state.muzik_acik
            if state.muzik_acik:
                pygame.mixer.music.unpause()
                if not pygame.mixer.music.get_busy():
                    try:
                        pygame.mixer.music.play(-1)
                    except Exception:
                        pass
            else:
                pygame.mixer.music.pause()

        if buton_ciz(state, "GERİ DÖN",
                     settings.EKRAN_GENISLIK / 2 - 150, 700, 300, 60,
                     settings.GRI, settings.ACIK_GRI, "geri") == "geri":
            state.oyun_durumu = "MENU"

    elif durum == "GELISTIRICILER":
        display.ekran.fill(settings.BEYAZ)
        yazi_yaz("GELİŞTİRİCİLER", am.font_orta, settings.SIYAH, settings.EKRAN_GENISLIK / 2, 200)
        yazi_yaz("Yapımcı: Atagün Körükmez",
                 am.font_oyun_stat, settings.SIYAH, settings.EKRAN_GENISLIK / 2, 400)
        yazi_yaz("Tasarım & Kodlama: Atagün Körükmez",
                 am.font_oyun_stat, settings.SIYAH, settings.EKRAN_GENISLIK / 2, 450)
        yazi_yaz("Mutant Sivas Kangalları: Sivas Yaylaları",
                 am.font_oyun_stat, settings.SIYAH, settings.EKRAN_GENISLIK / 2, 500)
        if buton_ciz(state, "GERİ DÖN",
                     settings.EKRAN_GENISLIK / 2 - 150, 700, 300, 60,
                     settings.GRI, settings.ACIK_GRI, "geri") == "geri":
            state.oyun_durumu = "MENU"


def sonuclari_ciz(state):
    """Oyun bitti veya kazanıldı ekranını çizer."""
    if state.oyun_bitti:
        overlay = pygame.Surface((settings.EKRAN_GENISLIK * 2, settings.EKRAN_YUKSEKLIK * 2))
        overlay.set_alpha(150)
        overlay.fill(settings.SIYAH)
        display.ekran.blit(overlay, (0, 0))
        yazi_yaz("KANGALLAR SENI YAKALADI!", am.font_buyuk, settings.KIRMIZI,
                 settings.EKRAN_GENISLIK / 2, settings.EKRAN_YUKSEKLIK / 2 - 50)
        if buton_ciz(state, "MENUYE DON",
                     settings.EKRAN_GENISLIK / 2 - 150, settings.EKRAN_GENISLIK / 2 + 50,
                     300, 60, settings.SIYAH, settings.GRI, "menu") == "menu":
            state.oyun_durumu = "MENU"
            if state.muzik_acik:
                pygame.mixer.music.play(-1)

    elif state.oyun_kazanildi:
        overlay = pygame.Surface((settings.EKRAN_GENISLIK * 2, settings.EKRAN_YUKSEKLIK * 2))
        overlay.set_alpha(200)
        overlay.fill(settings.KOYU_YESIL)
        display.ekran.blit(overlay, (0, 0))
        yazi_yaz("TEBRİKLER! SIVAS'IN SEFİRİ'Nİ İNDİRDİN!", am.font_buyuk, settings.BEYAZ,
                 settings.EKRAN_GENISLIK / 2, settings.EKRAN_YUKSEKLIK / 2 - 50)
        if buton_ciz(state, "MENUYE DON",
                     settings.EKRAN_GENISLIK / 2 - 150, settings.EKRAN_GENISLIK / 2 + 50,
                     300, 60, settings.SIYAH, settings.BEYAZ, "menu") == "menu":
            state.oyun_durumu = "MENU"
            if state.muzik_acik:
                pygame.mixer.music.play(-1)


def market_menusu_ciz(state):
    """Market ekranını çizer ve satın alma işlemlerini yürütür."""
    global mevcut_market_esyalari
    if not mevcut_market_esyalari:
        market_esyalari_yenile()

    # Blur arka plan yoksa koyu bir katman çek
    if state.arkaplan_blur:
        display.ekran.blit(state.arkaplan_blur, (0, 0))
    else:
        overlay = pygame.Surface((settings.EKRAN_GENISLIK, settings.EKRAN_YUKSEKLIK), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        display.ekran.blit(overlay, (0, 0))

    yazi_yaz("Satıcının Marketi", am.font_buyuk, settings.SARI, settings.EKRAN_GENISLIK / 2, 80)
    yazi_yaz(f"Mevcut EXP: {state.oyuncu.exp}", am.font_orta, settings.MAVI, settings.EKRAN_GENISLIK / 2, 140)

    slot_gen = 360
    slot_yuk = 350
    bas_x    = (settings.EKRAN_GENISLIK - (3 * slot_gen + 2 * 50)) / 2
    y_pos    = 200

    for i in range(3):
        x_pos = bas_x + i * (slot_gen + 50)
        esya  = mevcut_market_esyalari[i] if i < len(mevcut_market_esyalari) else None

        pygame.draw.rect(display.ekran, settings.GRI,   (x_pos, y_pos, slot_gen, slot_yuk), border_radius=15)
        pygame.draw.rect(display.ekran, settings.BEYAZ, (x_pos, y_pos, slot_gen, slot_yuk), 3, border_radius=15)

        if esya:
            img = am.market_img_yukle(esya["gorsel_adi"])
            if img:
                display.ekran.blit(img, (x_pos + 15, y_pos + 15))
            else:
                pygame.draw.rect(display.ekran, settings.SARI, (x_pos + 15, y_pos + 15, 100, 100))

            kx, ky = x_pos + 130, y_pos + 15
            kw, kh = slot_gen - 145, 240
            pygame.draw.rect(display.ekran, (80, 80, 80), (kx, ky, kw, kh), border_radius=10)
            pygame.draw.rect(display.ekran, settings.SIYAH, (kx, ky, kw, kh), 2, border_radius=10)

            coklu_satir_yaz(esya["ad"],          am.font_debug, settings.SARI,  kx + kw / 2, ky + 30,  True)
            coklu_satir_yaz(esya["aciklama"],    am.font_debug, settings.BEYAZ, kx + kw / 2, ky + 110, True)
            coklu_satir_yaz(esya["ozellikler"], am.font_debug, settings.YESIL, kx + kw / 2, ky + 200, True)

            btn_w, btn_h = 200, 50
            btn_x = x_pos + (slot_gen - btn_w) / 2
            btn_y = y_pos + slot_yuk - btn_h - 20

            if state.oyuncu.exp >= esya["fiyat"]:
                r_aktif, r_pasif = settings.YESIL, settings.KOYU_YESIL
            else:
                r_aktif, r_pasif = settings.GRI, settings.ACIK_GRI

            etiket = f"SATIN AL ({esya['fiyat']} EXP)"
            if buton_ciz(state, etiket, btn_x, btn_y, btn_w, btn_h, r_aktif, r_pasif, f"satin_al_{i}") == f"satin_al_{i}":
                if state.oyuncu.exp >= esya["fiyat"]:
                    state.oyuncu.exp          -= esya["fiyat"]
                    state.oyuncu.hasar        += esya.get("etki_hasar", 0)
                    state.oyuncu.kritik_sansi  = min(100, state.oyuncu.kritik_sansi + esya.get("etki_kritik", 0))
                    mevcut_market_esyalari[i]  = None
        else:
            yazi_yaz("SATILDI", am.font_kucuk, (200, 200, 200),
                     x_pos + slot_gen / 2, y_pos + slot_yuk / 2)

    bx = settings.EKRAN_GENISLIK / 2
    if buton_ciz(state, "YENİLE", bx - 350, 600, 300, 80, settings.SARI, (180, 150, 0), "degisim") == "degisim":
        market_esyalari_yenile()
    if buton_ciz(state, "ÇIKIŞ",  bx + 50,  600, 300, 80, settings.KIRMIZI, settings.KOYU_KIRMIZI, "cikis") == "cikis":
        state.oyun_durumu = "OYUN"
