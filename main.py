"""
main.py  —  Escape From Sivas
Giriş noktası. Import sırası önemli:
  1. settings   → pygame.init() + sabitler
  2. display    → ekran oluştur  (convert() için gerekli)
  3. asset_manager → görseller/sesler/fontlar yükle (ekran gerekli)
  4. diğer modüller
"""
import pygame

# 1 ─ Sabitler ve pygame başlatma
import settings                             # noqa: E402 (yan etki: pygame.init)

# 2 ─ Ekranı oluştur
from core import display
display.init()

# 3 ─ Assetleri yükle (ekran hazır olduktan sonra)
import core.asset_manager as am             # noqa: E402
am.init()
am.muzik_baslat()

# 4 ─ Oyun modülleri
from game.state        import GameState
from game.game_manager import oyunu_sifirla, oyun_mantigini_isle, oyun_ekranini_ciz
from ui.menus          import menuleri_ciz, market_menusu_ciz

# ── Başlangıç durumu ──────────────────────────────────────────────────
state = GameState()

# ── Ana döngü ─────────────────────────────────────────────────────────
while state.calisiyor:
    display.saat.tick(settings.FPS)
    state.su_an = pygame.time.get_ticks()

    # Olaylar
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

    # Tek seferlik eylemler (menüden "Oyna" tıklaması gibi)
    if state.istenen_eylem == "sifirla":
        oyunu_sifirla(state)    # istenen_eylem içeride None'a döner

    # ── Çizim ─────────────────────────────────────────────────────────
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
