import pygame

# Pygame başlatma (diğer modüller import etmeden önce çalışır)
pygame.init()
pygame.mixer.init()

# Ekran boyutları (display.init() tarafından güncellenir)
EKRAN_GENISLIK  = 1920
EKRAN_YUKSEKLIK = 1080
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
OYUNCU_MAKS_CAN        = 50
OYUNCU_MAKS_KALKAN     = 50
OYUNCU_BASLANGIC_HASAR = 25
OYUNCU_BASLANGIC_KRITIK = 15
OYUNCU_BASLANGIC_SALDIRI_HIZI = 2.5
OYUNCU_BASLANGIC_HIZ   = 8

# Bomba Ayarları
BOMBA_BEKLEME_SURESI = 10000
BOMBA_MENZILI        = 400
BOMBA_YARICAPI       = 180
BOMBA_HASARI         = 100

# Boss Ayarları
BOSS_YETENEK_BEKLEME = 8000
BOSS_MAKS_CAN        = 5000
BOSS_HIZ             = 3.0
BOSS_HASAR           = 40
BOSS_BOYUT           = 250
BOSS_SKOR_ESIGI      = 20

# Yaratık Ayarları
YARATIK_BOYUT          = 80
YARATIK_MAKS_CAN       = 50
BASLANGIC_YARATIK_HIZI = 1
BASLANGIC_SPAWN_SURESI = 120

# Spawn / Zamanlama Ayarları
SANDIK_SPAWN_SURESI  = 600
KAYISI_SPAWN_SURESI  = 900
HIZLANMA_SURESI      = 600

# Diğer Ayarlar
MERMI_HIZI             = 20
ANIMASYON_HIZI         = 20
KAMERA_YUMUSAKLIK      = 0.1
BUTON_BEKLEME_SURESI   = 150
SATICI_ALGILAMA_MESAFESI = 300

