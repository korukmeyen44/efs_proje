import pygame

# Pygame başlatma (diğer modüller import etmeden önce çalışır)
pygame.init()
pygame.mixer.init()

# Ekran boyutları (gerçek çözünürlüğe göre)
_info = pygame.display.Info()
EKRAN_GENISLIK  = _info.current_w
EKRAN_YUKSEKLIK = _info.current_h
HARITA_GENISLIK  = EKRAN_GENISLIK  * 2
HARITA_YUKSEKLIK = EKRAN_YUKSEKLIK * 2

FPS = 120

# ── Renkler (RGB) ─────────────────────────────────────────────────────
SIYAH        = (0,   0,   0)
BEYAZ        = (240, 240, 240)
GRI          = (100, 100, 100)
ACIK_GRI     = (200, 200, 200)
YESIL        = (46,  204, 113)
KOYU_YESIL   = (30,  132,  73)
KIRMIZI      = (231,  76,  60)
KOYU_KIRMIZI = (192,  57,  43)
SARI         = (241, 196,  15)
MAVI         = (52,  152, 219)
TURUNCU      = (230, 126,  34)
KAHVERENGI   = (139,  69,  19)
MOR          = (142,  68, 173)

# ── Oyun Mekaniği ─────────────────────────────────────────────────────
OYUNCU_BOYUT           = 100
YARATIK_BOYUT          = 80
MERMI_HIZI             = 20
BASLANGIC_YARATIK_HIZI = 1
BASLANGIC_SPAWN_SURESI = 120
ANIMASYON_HIZI         = 20
BOSS_SKOR_ESIGI        = 1
KAMERA_YUMUSAKLIK      = 0.1
