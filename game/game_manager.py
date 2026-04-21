"""
game/game_manager.py
Oyun mantığı: sprite güncelleme, çarpışma, spawn, kamera, çizim.
"""
import pygame
import math
import random

import settings
import core.asset_manager as am
from core import display

from entities.player      import Oyuncu
from entities.enemies     import Yaratik, Boss
from entities.projectiles import Mermi, Patlama
from entities.items       import Sandik, Kayisi, ExpParcasi, Satici

from ui.widgets import bar_ciz, yazi_yaz
from ui.hud     import arayuz_ciz
from ui.menus   import sonuclari_ciz


# ── Sıfırlama ─────────────────────────────────────────────────────────
def oyunu_sifirla(state):
    """Tüm sprite gruplarını temizler ve yeni bir oyun başlatır."""
    for grup in (
        state.tum_sprite_grubu, state.mermiler, state.yaratiklar,
        state.sandiklar, state.kayisilar, state.exp_parcalari,
        state.efektler, state.boss_grubu, state.boss_yetenekleri, state.saticilar,
    ):
        grup.empty()

    state.oyuncu = Oyuncu()
    state.tum_sprite_grubu.add(state.oyuncu)

    state.mevcut_yaratik_hizi = settings.BASLANGIC_YARATIK_HIZI
    state.spawn_suresi        = settings.BASLANGIC_SPAWN_SURESI
    state.hizlanma_sayaci     = 0
    state.sayac               = 0
    state.skor                = 0
    state.sandik_sayaci       = 0
    state.kayisi_sayaci       = 0
    state.kayan_yazilar       = []
    state.oyun_bitti          = False
    state.oyun_kazanildi      = False
    state.boss_geldi_mi       = False
    state.arkaplan_blur       = None
    state.istenen_eylem       = None
    state.oyun_durumu         = "OYUN"

    pygame.mixer.music.stop()

    satici = Satici(
        random.randint(200, settings.HARITA_GENISLIK  - 200),
        random.randint(200, settings.HARITA_YUKSEKLIK - 200),
    )
    state.saticilar.add(satici)
    state.tum_sprite_grubu.add(satici)


# ── Oyun mantığı ──────────────────────────────────────────────────────
def oyun_mantigini_isle(state):
    """Her frame çağrılır: güncelleme, çarpışma, spawn, input."""
    su_an  = state.su_an
    oyuncu = state.oyuncu

    # Sprite güncellemeleri
    oyuncu.update()
    state.mermiler.update()
    for yrt in state.yaratiklar:
        yrt.update(oyuncu.rect.center, state.mevcut_yaratik_hizi)
    state.efektler.update()
    for b in state.boss_grubu:
        b.update(oyuncu.rect.center, state.boss_yetenekleri, state.tum_sprite_grubu, state.ses_acik)
    state.boss_yetenekleri.update()
    for satici in state.saticilar:
        satici.update(oyuncu.rect.center)

    # Hedef kamera konumu (oyuncuyu ortalar)
    hedef_x = oyuncu.rect.centerx - settings.EKRAN_GENISLIK  // 2
    hedef_y = oyuncu.rect.centery - settings.EKRAN_YUKSEKLIK // 2

    # Yumuşak geçiş (Lerp)
    state.kamera_x += (hedef_x - state.kamera_x) * settings.KAMERA_YUMUSAKLIK
    state.kamera_y += (hedef_y - state.kamera_y) * settings.KAMERA_YUMUSAKLIK

    # Kamera sınırları (Clamp)
    state.kamera_x = max(0.0, min(state.kamera_x, settings.HARITA_GENISLIK  - settings.EKRAN_GENISLIK))
    state.kamera_y = max(0.0, min(state.kamera_y, settings.HARITA_YUKSEKLIK - settings.EKRAN_YUKSEKLIK))

    # ── Sol tık: Ateş et ──────────────────────────────────────────────
    mouse_tuslar   = pygame.mouse.get_pressed()
    bekleme_suresi = 1000 / oyuncu.saldiri_hizi
    if mouse_tuslar[0] and su_an - oyuncu.son_ates_zamani > bekleme_suresi:
        oyuncu.son_ates_zamani = su_an
        mx, my   = pygame.mouse.get_pos()
        dunya_mx = mx + state.kamera_x
        dunya_my = my + state.kamera_y
        is_crit  = random.randint(1, 100) <= oyuncu.kritik_sansi
        hasar    = oyuncu.hasar * 2 if is_crit else oyuncu.hasar
        mermi    = Mermi(oyuncu.rect.centerx, oyuncu.rect.centery, dunya_mx, dunya_my, hasar, is_crit)
        state.tum_sprite_grubu.add(mermi)
        state.mermiler.add(mermi)
        if state.ses_acik and am.ses_ates:
            am.ses_ates.play()

    # ── Sağ tık: Bomba ────────────────────────────────────────────────
    if mouse_tuslar[2] and su_an - oyuncu.son_bomba_zamani >= oyuncu.bomba_bekleme_suresi:
        mx, my   = pygame.mouse.get_pos()
        dunya_mx = mx + state.kamera_x
        dunya_my = my + state.kamera_y
        mesafe   = math.hypot(dunya_mx - oyuncu.rect.centerx, dunya_my - oyuncu.rect.centery)

        if mesafe > oyuncu.bomba_menzili:
            aci     = math.atan2(dunya_my - oyuncu.rect.centery, dunya_mx - oyuncu.rect.centerx)
            hedef_x = oyuncu.rect.centerx + math.cos(aci) * oyuncu.bomba_menzili
            hedef_y = oyuncu.rect.centery + math.sin(aci) * oyuncu.bomba_menzili
        else:
            hedef_x, hedef_y = dunya_mx, dunya_my

        oyuncu.son_bomba_zamani = su_an
        if state.ses_acik and am.ses_patlama:
            am.ses_patlama.play()
        patlama = Patlama(hedef_x, hedef_y, oyuncu.bomba_yaricapi)
        state.tum_sprite_grubu.add(patlama)
        state.efektler.add(patlama)

        for yrt in list(state.yaratiklar):
            if math.hypot(hedef_x - yrt.rect.centerx, hedef_y - yrt.rect.centery) <= oyuncu.bomba_yaricapi:
                yrt.can -= oyuncu.bomba_hasari
                state.kayan_yazilar.append({
                    "metin": str(oyuncu.bomba_hasari), "x": yrt.rect.centerx,
                    "y": yrt.rect.top, "sayac": 45, "renk": settings.SARI,
                })
                if yrt.can <= 0:
                    exp = ExpParcasi(yrt.rect.centerx, yrt.rect.centery)
                    state.tum_sprite_grubu.add(exp)
                    state.exp_parcalari.add(exp)
                    yrt.kill()
                    state.skor += 1

        for b in list(state.boss_grubu):
            if math.hypot(hedef_x - b.rect.centerx, hedef_y - b.rect.centery) <= oyuncu.bomba_yaricapi + b.boyut / 2:
                b.can -= oyuncu.bomba_hasari
                state.kayan_yazilar.append({
                    "metin": str(oyuncu.bomba_hasari), "x": b.rect.centerx,
                    "y": b.rect.top, "sayac": 45, "renk": settings.SARI,
                })
                if b.can <= 0:
                    b.kill()
                    state.oyun_kazanildi = True

    # ── Boss çağırma ──────────────────────────────────────────────────
    if state.skor >= settings.BOSS_SKOR_ESIGI and not state.boss_geldi_mi:
        state.boss_geldi_mi = True
        for yrt in list(state.yaratiklar):
            yrt.kill()
        boss = Boss(state.kamera_x, state.kamera_y)
        state.tum_sprite_grubu.add(boss)
        state.boss_grubu.add(boss)

    # ── Yaratık hızlanma ve spawn ─────────────────────────────────────
    if not state.boss_geldi_mi:
        state.hizlanma_sayaci += 1
        if state.hizlanma_sayaci >= 600:
            state.mevcut_yaratik_hizi = min(8.0, state.mevcut_yaratik_hizi + 0.2)
            state.hizlanma_sayaci = 0

        state.sayac += 1
        if state.sayac >= state.spawn_suresi:
            yrt = Yaratik(state.kamera_x, state.kamera_y)
            state.tum_sprite_grubu.add(yrt)
            state.yaratiklar.add(yrt)
            state.sayac = 0
            if state.spawn_suresi > 15:
                state.spawn_suresi -= 0.15

    # ── Sandık spawn ve toplama ───────────────────────────────────────
    state.sandik_sayaci += 1
    if state.sandik_sayaci >= 600:
        if len(state.sandiklar) < 5:
            s = Sandik(
                random.randint(100, settings.HARITA_GENISLIK  - 100),
                random.randint(100, settings.HARITA_YUKSEKLIK - 100),
            )
            state.tum_sprite_grubu.add(s)
            state.sandiklar.add(s)
        state.sandik_sayaci = 0

    for sandik in pygame.sprite.spritecollide(oyuncu, state.sandiklar, True):
        if state.ses_acik and am.ses_sandik:
            am.ses_sandik.play()
        stat = random.randint(1, 4)
        if stat == 1:
            artis = random.randint(2, 5)
            oyuncu.hasar += artis
            mesaj, renk = f"+{artis} Hasar!", settings.KOYU_KIRMIZI
        elif stat == 2:
            artis = round(random.uniform(0.1, 0.3), 1)
            oyuncu.saldiri_hizi += artis
            mesaj, renk = f"+{artis} Saldiri Hizi!", settings.SARI
        elif stat == 3:
            artis = random.randint(1, 3)
            oyuncu.kritik_sansi = min(100, oyuncu.kritik_sansi + artis)
            mesaj, renk = f"+%{artis} Kritik Sansi!", settings.MAVI
        else:
            artis = round(random.uniform(0.2, 0.5), 1)
            oyuncu.hareket_hizi = min(15, oyuncu.hareket_hizi + artis)
            mesaj, renk = f"+{artis} Hareket Hizi!", settings.YESIL
        state.kayan_yazilar.append({
            "metin": mesaj, "x": sandik.rect.centerx,
            "y": sandik.rect.top, "sayac": 90, "renk": renk,
        })

    # ── Kayısı spawn ve toplama ───────────────────────────────────────
    state.kayisi_sayaci += 1
    if state.kayisi_sayaci >= 900:
        if len(state.kayisilar) < 10:
            k = Kayisi(
                random.randint(100, settings.HARITA_GENISLIK  - 100),
                random.randint(100, settings.HARITA_YUKSEKLIK - 100),
            )
            state.tum_sprite_grubu.add(k)
            state.kayisilar.add(k)
        state.kayisi_sayaci = 0

    for kay in pygame.sprite.spritecollide(oyuncu, state.kayisilar, True):
        if state.ses_acik and am.ses_kayisi:
            am.ses_kayisi.play()
        oyuncu.can = min(oyuncu.maks_can, oyuncu.can + 5)
        state.kayan_yazilar.append({
            "metin": "+5 Can", "x": kay.rect.centerx,
            "y": kay.rect.top, "sayac": 90, "renk": settings.YESIL,
        })

    # ── EXP toplama ───────────────────────────────────────────────────
    for exp_p in pygame.sprite.spritecollide(oyuncu, state.exp_parcalari, True):
        oyuncu.exp += 10
        state.kayan_yazilar.append({
            "metin": "+10 EXP", "x": exp_p.rect.centerx,
            "y": exp_p.rect.top, "sayac": 60, "renk": settings.MAVI,
        })

    # ── Mermi → Yaratık çarpışması ────────────────────────────────────
    vuruslar = pygame.sprite.groupcollide(state.yaratiklar, state.mermiler, False, True)
    for yrt, vuran_mermiler in vuruslar.items():
        for m in vuran_mermiler:
            yrt.can -= m.hasar
            renk = settings.MAVI if m.is_crit else settings.SARI
            state.kayan_yazilar.append({
                "metin": str(m.hasar), "x": yrt.rect.centerx,
                "y": yrt.rect.top, "sayac": 45, "renk": renk,
            })
            if yrt.can <= 0:
                exp = ExpParcasi(yrt.rect.centerx, yrt.rect.centery)
                state.tum_sprite_grubu.add(exp)
                state.exp_parcalari.add(exp)
                yrt.kill()
                state.skor += 1
                break

    # ── Mermi → Boss çarpışması ───────────────────────────────────────
    if state.boss_geldi_mi:
        for b, vm in pygame.sprite.groupcollide(state.boss_grubu, state.mermiler, False, True).items():
            for m in vm:
                b.can -= m.hasar
                renk = settings.MAVI if m.is_crit else settings.SARI
                state.kayan_yazilar.append({
                    "metin": str(m.hasar), "x": b.rect.centerx,
                    "y": b.rect.top, "sayac": 45, "renk": renk,
                })
                if b.can <= 0:
                    b.kill()
                    state.oyun_kazanildi = True

    # ── Oyuncu hasar alma ─────────────────────────────────────────────
    def _oyuncu_oldu():
        if state.ses_acik and am.ses_olum:
            am.ses_olum.play()
        state.oyun_bitti = True

    if pygame.sprite.spritecollide(oyuncu, state.yaratiklar, False, pygame.sprite.collide_mask):
        oyuncu.hasar_al(20, state.ses_acik)
        if oyuncu.can <= 0:
            _oyuncu_oldu()

    if state.boss_geldi_mi:
        if pygame.sprite.spritecollide(oyuncu, state.boss_grubu, False, pygame.sprite.collide_mask):
            oyuncu.hasar_al(40, state.ses_acik)
            if oyuncu.can <= 0:
                _oyuncu_oldu()

    for lazer in state.boss_yetenekleri:
        if lazer.asama == "saldiri" and not lazer.hasar_verdi_mi:
            if pygame.sprite.collide_mask(oyuncu, lazer):
                oyuncu.hasar_al(75, state.ses_acik)
                lazer.hasar_verdi_mi = True
                if oyuncu.can <= 0:
                    _oyuncu_oldu()

    # ── Satıcı çarpışması → Market aç ────────────────────────────────
    for satici in state.saticilar:
        if pygame.sprite.collide_mask(oyuncu, satici):
            state.oyun_durumu = "MARKET"
            # Oyuncuyu geri it (içeri sıkışmasın)
            if oyuncu.yon == "sag":    oyuncu.rect.x -= int(oyuncu.hareket_hizi * 5)
            elif oyuncu.yon == "sol":  oyuncu.rect.x += int(oyuncu.hareket_hizi * 5)
            elif oyuncu.yon == "on":   oyuncu.rect.y -= 40
            elif oyuncu.yon == "arka": oyuncu.rect.y += 40
            # O anki oyun ekranını blur olarak sakla
            _oyun_ekranini_ciz(state)
            boyut = display.ekran.get_size()
            try:
                state.arkaplan_blur = pygame.transform.box_blur(display.ekran, 15)
            except AttributeError:
                kucuk = pygame.transform.smoothscale(display.ekran, (boyut[0] // 15, boyut[1] // 15))
                state.arkaplan_blur = pygame.transform.smoothscale(kucuk, boyut)
            karartma = pygame.Surface(boyut, pygame.SRCALPHA)
            karartma.fill((0, 0, 0, 80))
            state.arkaplan_blur.blit(karartma, (0, 0))
            break


# ── Çizim ─────────────────────────────────────────────────────────────
def oyun_ekranini_ciz(state):
    """Dışarıya açık çizim fonksiyonu."""
    _oyun_ekranini_ciz(state)


def _oyun_ekranini_ciz(state):
    """Dünya + HUD + kayan yazılar + sonuç ekranlarını çizer."""
    cam_x  = state.kamera_x
    cam_y  = state.kamera_y
    oyuncu = state.oyuncu
    su_an  = state.su_an

    display.ekran.fill(settings.SIYAH)
    display.ekran.blit(am.img_zemin, (-cam_x, -cam_y))

    # Bomba menzil çemberi
    ox, oy = oyuncu.rect.centerx - cam_x, oyuncu.rect.centery - cam_y
    r      = oyuncu.bomba_menzili
    surf   = pygame.Surface((r * 2, r * 2), pygame.SRCALPHA)
    renk   = (0, 255, 0, 60) if su_an - oyuncu.son_bomba_zamani >= oyuncu.bomba_bekleme_suresi else (150, 150, 150, 30)
    pygame.draw.circle(surf, renk, (r, r), r, 2)
    display.ekran.blit(surf, (ox - r, oy - r))

    # Sprite'ları çiz
    for sprite in state.tum_sprite_grubu:
        display.ekran.blit(sprite.image, (sprite.rect.x - cam_x, sprite.rect.y - cam_y))

        if isinstance(sprite, Yaratik):
            bw, bh = 50, 8
            bx = sprite.rect.centerx - cam_x - bw / 2
            by = sprite.rect.top     - cam_y - 15
            bar_ciz(bx, by, bw, bh, sprite.maks_can, sprite.can, settings.KIRMIZI, settings.GRI)

        elif isinstance(sprite, Satici):
            yazi_yaz("Satici", am.font_oyun_stat, settings.SARI,
                     sprite.rect.centerx - cam_x, sprite.rect.top - cam_y - 20, True)

    # Kayan yazılar
    for yazi in state.kayan_yazilar[:]:
        yazi["y"]     -= 1.5
        yazi["sayac"] -= 1
        yazi_yaz(yazi["metin"], am.font_kayan_yazi, yazi["renk"],
                 yazi["x"] - cam_x, yazi["y"] - cam_y, True)
        if yazi["sayac"] <= 0:
            state.kayan_yazilar.remove(yazi)

    # HUD ve sonuç ekranları
    arayuz_ciz(state)
    sonuclari_ciz(state)
