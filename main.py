"""
main.py  —  Escape From Sivas
Oyunun başladığı yer. Import sırası bu şekilde olmalı,
çünkü pygame.init ve ekran açılmadan görselleri yükleyemiyoruz.
"""
import pygame

# Önce sabitler — settings içinde pygame.init() çalışıyor
import settings                             # noqa: E402

# Ekranı aç
from core import display
display.init()

# Ekran açıldıktan sonra görselleri ve sesleri yükle
import core.asset_manager as am             # noqa: E402
am.init()
am.muzik_baslat()

# Geri kalan modüller
from game.state        import GameState
from game.game_manager import oyunu_sifirla, oyun_mantigini_isle, oyun_ekranini_ciz
from ui.menus          import menuleri_ciz, market_menusu_ciz

state = GameState()

# Ana döngü
while state.calisiyor:
    display.saat.tick(settings.FPS)
    state.su_an = pygame.time.get_ticks()

    # Klavye/fare olayları
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            state.calisiyor = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if state.oyun_durumu == "OYUN":
                    state.oyun_durumu = "MENU"
                    if state.muzik_acik:
                        pygame.mixer.music.play(-1)
                elif state.oyun_durumu == "MARKET":
                    state.oyun_durumu = "OYUN"
                elif state.oyun_durumu == "MENU":
                    state.calisiyor = False
                else:
                    state.oyun_durumu = "MENU"

    # "Oyna" butonuna basıldıysa oyunu sıfırla
    if state.istenen_eylem == "sifirla":
        oyunu_sifirla(state)    # istenen_eylem içeride None'a döner

    # Hangi ekran gösterilecek?
    if state.oyun_durumu in ("MENU", "AYARLAR", "GELISTIRICILER"):
        menuleri_ciz(state)

    elif state.oyun_durumu == "OYUN":
        if not state.oyun_bitti and not state.oyun_kazanildi:
            oyun_mantigini_isle(state)
        oyun_ekranini_ciz(state)

    elif state.oyun_durumu == "MARKET":
        market_menusu_ciz(state)

    pygame.display.flip()

pygame.quit()
