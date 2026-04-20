"""
ui/hud.py
Oyun içi HUD (can, kalkan, stat ikonları, boss barı, bomba cooldown).
"""
import pygame
from core import display
import settings
import core.asset_manager as am
from ui.widgets import yazi_yaz, bar_ciz


def arayuz_ciz(state):
    """GameState nesnesini alarak tüm HUD öğelerini çizer."""
    oyuncu = state.oyuncu
    su_an  = state.su_an

    # Sol üst köşe: Skor ve EXP
    yazi_yaz(f"Skor: {state.skor}", am.font_oyun_skor, settings.BEYAZ, 20, 20, False)
    yazi_yaz(f"EXP: {oyuncu.exp}",  am.font_oyun_skor, settings.BEYAZ, 20, 60, False)

    # Boss can barı (üst orta)
    if state.boss_geldi_mi:
        for b in state.boss_grubu:
            bg  = 800
            bx  = settings.EKRAN_GENISLIK / 2 - bg / 2
            bar_ciz(bx, 30, bg, 30, b.maks_can, b.can, settings.MOR, settings.GRI)
            yazi_yaz(
                f"SIVAS'IN SEFİRİ - {int(b.can)}/{b.maks_can}",
                am.font_oyun_skor, settings.BEYAZ, settings.EKRAN_GENISLIK / 2, 45
            )

    # Can ve Kalkan barları (alt orta)
    bg   = 500
    byuk = 35
    bx   = settings.EKRAN_GENISLIK / 2 - bg / 2

    kalkan_y = settings.EKRAN_YUKSEKLIK - 160
    bar_ciz(bx, kalkan_y, bg, byuk, oyuncu.maks_kalkan, oyuncu.kalkan, settings.MAVI, settings.GRI)
    yazi_yaz(
        f"{int(oyuncu.kalkan)} / {oyuncu.maks_kalkan}",
        am.font_debug, settings.BEYAZ,
        settings.EKRAN_GENISLIK / 2, kalkan_y + byuk / 2
    )

    can_y = settings.EKRAN_YUKSEKLIK - 120
    bar_ciz(bx, can_y, bg, byuk, oyuncu.maks_can, oyuncu.can, settings.KIRMIZI, settings.GRI)
    yazi_yaz(
        f"{int(oyuncu.can)} / {oyuncu.maks_can}",
        am.font_debug, settings.BEYAZ,
        settings.EKRAN_GENISLIK / 2, can_y + byuk / 2
    )

    # Stat ikonları (alt orta)
    stat_y = settings.EKRAN_YUKSEKLIK - 70
    statlar = [
        (am.icon_hasar,   f": {oyuncu.hasar}"),
        (am.icon_saldiri, f": {oyuncu.saldiri_hizi:.1f}"),
        (am.icon_kritik,  f": %{oyuncu.kritik_sansi}"),
        (am.icon_hiz,     f": {oyuncu.hareket_hizi:.1f}"),
    ]

    toplam_gen = (
        sum(ic.get_width() + 5 + am.font_oyun_stat.size(t)[0] + 40 for ic, t in statlar) - 40
    )
    start_x = (settings.EKRAN_GENISLIK - toplam_gen) / 2

    for icon, text in statlar:
        display.ekran.blit(icon, (start_x, stat_y))
        yazi_y = stat_y + icon.get_height() / 2 - am.font_oyun_stat.get_height() / 2
        yazi_yaz(text, am.font_oyun_stat, settings.BEYAZ, start_x + icon.get_width() + 5, yazi_y, False)
        start_x += icon.get_width() + 5 + am.font_oyun_stat.size(text)[0] + 40

    # Bomba ikonu ve cooldown
    bomba_x = (settings.EKRAN_GENISLIK - toplam_gen) / 2 - 100
    display.ekran.blit(am.icon_bomba, (bomba_x, stat_y - 5))

    gecen = su_an - oyuncu.son_bomba_zamani
    if gecen < oyuncu.bomba_bekleme_suresi:
        kalan   = (oyuncu.bomba_bekleme_suresi - gecen) / 1000.0
        overlay = pygame.Surface(
            (am.icon_bomba.get_width(), am.icon_bomba.get_height()), pygame.SRCALPHA
        )
        overlay.fill((0, 0, 0, 180))
        display.ekran.blit(overlay, (bomba_x, stat_y - 5))
        yazi_yaz(
            f"{kalan:.1f}", am.font_debug, settings.BEYAZ,
            bomba_x + am.icon_bomba.get_width() / 2,
            stat_y - 5 + am.icon_bomba.get_height() / 2
        )
