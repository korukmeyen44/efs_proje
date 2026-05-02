"""
ui/widgets.py
Temel çizim araçları: yazı, buton, bar.
Tüm çizimler `core.display.ekran` yüzeyine yapılır.
"""
import pygame
from core import display
import settings
import core.asset_manager as am


def yazi_yaz(text: str, font, renk, x, y, merkez=True):
    """Gölgeli yazı yazar."""
    if not font: return
    golge = font.render(text, True, settings.SIYAH)
    yazi  = font.render(text, True, renk)
    if merkez:
        rect = yazi.get_rect(center=(x, y))
        display.ekran.blit(golge, (rect.x + 2, rect.y + 2))
        display.ekran.blit(yazi,  rect)
    else:
        display.ekran.blit(golge, (x + 2, y + 2))
        display.ekran.blit(yazi,  (x, y))


def coklu_satir_yaz(text: str, font, renk, x, y, merkez=True):
    """Satır ayrımlı (\\n) metni birden fazla satırda yazar."""
    if not font: return
    satirlar    = text.split("\n")
    toplam_h    = len(satirlar) * font.get_linesize()
    baslangic_y = y - toplam_h / 2 if merkez else y
    for i, satir in enumerate(satirlar):
        yazi_yaz(satir, font, renk, x, baslangic_y + i * font.get_linesize(), merkez)


def bar_ciz(x, y, genislik, yukseklik, maks_deger, mevcut_deger, on_renk, arka_renk):
    """Dolu/boş oranına göre dolum barı çizer."""
    if maks_deger <= 0: oran = 0
    else: oran = max(0, mevcut_deger) / maks_deger
    dolu_genislik = int(genislik * oran)
    pygame.draw.rect(display.ekran, arka_renk, (x, y, genislik, yukseklik), border_radius=5)
    if dolu_genislik > 0:
        pygame.draw.rect(display.ekran, on_renk, (x, y, dolu_genislik, yukseklik), border_radius=5)
    pygame.draw.rect(display.ekran, settings.SIYAH, (x, y, genislik, yukseklik), 2, border_radius=5)


def buton_ciz(state, text: str, x, y, w, h, renk_aktif, renk_pasif, action=None):
    """
    Dikdörtgen metin butonu çizer.
    Tıklandığında `action` değerini, aksi halde None döner.
    """
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()

    hovering = x < mouse[0] < x + w and y < mouse[1] < y + h
    renk = renk_aktif if hovering else renk_pasif
    pygame.draw.rect(display.ekran, renk,          (x, y, w, h), border_radius=10)
    pygame.draw.rect(display.ekran, settings.SIYAH, (x, y, w, h), 3, border_radius=10)

    yazi_yaz(text, am.font_kucuk, settings.BEYAZ, x + w / 2, y + h / 2)

    if hovering and click[0] == 1 and action is not None:
        if state.su_an - state.son_tiklama_zamani > settings.BUTON_BEKLEME_SURESI:
            state.son_tiklama_zamani = state.su_an
            return action
    return None


def resimli_buton_ciz(state, img, x, y, action=None):
    """
    Görsel buton çizer. Hover'da açık renk efekti uygular.
    Tıklandığında `action` değerini, aksi halde None döner.
    """
    if not img: return None
    rect  = img.get_rect(topleft=(x, y))
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()

    gosterilecek = img
    if rect.collidepoint(mouse):
        gosterilecek = img.copy()
        gosterilecek.fill((50, 50, 50), special_flags=pygame.BLEND_RGB_ADD)
        if click[0] == 1 and action is not None:
            if state.su_an - state.son_tiklama_zamani > settings.BUTON_BEKLEME_SURESI:
                state.son_tiklama_zamani = state.su_an
                display.ekran.blit(gosterilecek, rect)
                return action

    display.ekran.blit(gosterilecek, rect)
    return None
