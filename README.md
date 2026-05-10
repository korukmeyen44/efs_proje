# Escape From Sivas — Sivas'tan Kaçış 🚀

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![Pygame](https://img.shields.io/badge/pygame-2.0%2B-green.svg)](https://www.pygame.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Escape From Sivas**, Python ve Pygame kütüphanesi kullanılarak geliştirilmiş, Roguelite BulletHeaven bir hayatta kalma oyunudur. Oyuncular, sürekli güçlenen yaratık dalgalarına karşı koyarak, deneyim puanları (EXP) toplar, karakterlerini geliştirir ve nihayetinde boss ile savaşırlar.

## 🎮 Oyunun Konusu

Sivas'ın zorlu bozkırlarında mahsur kalan kahramanımız, her yönden akın akın gelen yaratıklara karşı hayatta kalmaya çalışıyor. Yerel güçlendiricileri (örneğin can ve kalkan yenileyen şifalı kayısılar ve gizemli sandıklar) toplayarak güçlenmeli, yolda karşılaştığı Gezgin Satıcı'dan (Market) özel yetenek geliştirmeleri satın almalı ve skoru 20'yi geçtiğinde ortaya çıkan devasa Sivas Boss'unu alt ederek bu amansız topraklardan kaçmalıdır!

---

## ✨ Öne Çıkan Özellikler

- **Dinamik Tam Ekran Çözünürlüğü:** Her bilgisayarda monitör çözünürlüğünü otomatik olarak algılayan ve tam ekran (`pygame.FULLSCREEN`) açılan esnek ekran sistemi.
- **Akıcı Kamera Takibi (Camera Lerp):** Oyuncuyu ekranın merkezinde tutan ve harita sınırlarına yaklaştıkça yumuşak bir şekilde yavaşlayan doğrusal enterpolasyonlu (Lerp) kamera sistemi.
- **Gelişmiş Çatışma ve Fizik Mekanikleri:**
  - **Çapraz Hareket Normalizasyonu:** Yatay ve dikey hareketlerin birleştiğinde oyuncunun %41 daha hızlı hareket etmesini engelleyen matematiksel normalizasyon vektör sistemi.
  - **Piksel Hassasiyetli Çarpışma (Pixel-Perfect Collision Mask):** Dikdörtgen kutular yerine görsellerin saydam olmayan piksellerine göre gerçekçi hasar alma tespiti.
  - **Kayan Hasar Yazıları:** Verilen hasarları görselleştiren, yukarı doğru kayarak sönen hasar efektleri.
- **Kalkan ve Can Sistemi:** Önce kalkanı eriten, ardından cana hasar veren ve 7 saniye boyunca hasar alınmadığında saniyede bir otomatik yenilenen yenilikçi savunma mekanizması.
- **İki Aşamalı Düşman Yapay Zekası:**
  - Sürekli olarak oyuncuya doğru trigonometrik açılarla (`math.atan2`) hareket eden standart düşmanlar.
  - Skor barajı aşıldığında ortaya çıkan, devasa can havuzuna sahip ve özel lazer saldırıları yapabilen Boss.
- **Geliştirme Pazarı (Market):** Oyun içinde Satıcı karakterine yaklaşıldığında açılan, toplanan kaynaklarla hasar, saldırı hızı, kritik vuruş ve hareket hızı gibi istatistikleri kalıcı olarak yükseltme imkanı sunan menü.
- **Ses ve Atmosfer:** Oyun içi arka plan müzikleri, sol tık ateş sesleri, sağ tık bomba patlama sesleri (`ses_bomba.mp3`) ve menü geçiş sesleri ile desteklenen zengin işitsel deneyim.

---

## ⌨️ Oyun Kontrolleri

| Kontrol                   | Eylem / İşlev                                                                       |
| :------------------------ | :---------------------------------------------------------------------------------- |
| **`W` / `A` / `S` / `D`** | Karakter Hareketi (Yukarı / Sol / Aşağı / Sağ)                                      |
| **`Fare Sol Tık`**        | Mermi Ateşleme (Fare imlecinin olduğu yöne doğru)                                   |
| **`Fare Sağ Tık`**        | Güçlü Alan Hasarı Veren Bomba Bırakma (10 saniye bekleme süreli)                    |
| **`ESC`**                 | Menüye Dönüş / Oyunu Duraklatma / Marketten Çıkış                                   |
| **`Satıcıya Yaklaşma`**   | Karakter satıcının algılama mesafesine girdiğinde **Market Ekranı** otomatik açılır |

---

## 📂 Proje Yapısı

Proje, temiz kod prensiplerine ve Nesne Yönelimli Programlama (OOP) standartlarına uygun olarak modüler bir mimariyle tasarlanmıştır:

```text
efs_proje/
│
├── main.py                     # Oyunun ana giriş noktası, oyun döngüsünü (Game Loop) ve ekran durumlarını yönetir.
├── settings.py                 # Ekran boyutları, renkler, oyuncu/düşman/bomba temel istatistikleri ve sabit değerleri barındırır.
├── aciklama.md                 # Projede kullanılan Pygame kavramlarının detaylı teknik açıklamaları ve kod örnekleri.
│
├── core/                       # Oyunun çekirdek sistemleri
│   ├── __init__.py
│   ├── display.py              # Pencere oluşturma, çözünürlük algılama ve FPS kontrol saati ayarları.
│   └── asset_manager.py        # Görsellerin, seslerin ve müziklerin yüklenmesi, optimize edilmesi ve çalınması.
│
├── entities/                   # Oyun içi nesneler ve karakter sınıfları
│   ├── __init__.py
│   ├── player.py               # Oyuncu sınıfı (can, kalkan, hareket, ateş etme, hasar alma, seviye atlama).
│   ├── enemies.py              # Standart Yaratıklar ve Lazer fırlatan gelişmiş Boss düşman yapay zekası.
│   ├── projectiles.py          # Oyuncu mermileri, Boss lazerleri ve bomba patlama dairesi efektleri.
│   └── items.py                # Toplanabilir nesneler (EXP Parçaları, Can/Kalkan veren Sandıklar ve şifalı Kayısılar).
│
├── game/                       # Oyun mantığı ve durum yönetimi
│   ├── __init__.py
│   ├── state.py                # Oyunun anlık durumunu (skor, can, aktif gruplar, kamera koordinatları) tutan sınıf.
│   └── game_manager.py         # Çarpışma kontrolleri, ekran sarsıntısı, oyun sıfırlama ve çizim koordinasyonu.
│
└── ui/                         # Arayüz ve ekran tasarımları
    ├── __init__.py
    ├── hud.py                  # Oyun içi Can, Kalkan, Seviye, EXP Barı, Skor ve Bomba bekleme süresi göstergeleri.
    ├── menus.py                # Ana Menü, Ayarlar, Geliştiriciler (Credits) ve Alışveriş (Market) ekranları.
    └── widgets.py              # Menülerde kullanılan tıklanabilir şık butonlar ve metin kutuları.
```

---

## 🛠️ Kurulum ve Çalıştırma

Oyunu yerel bilgisayarınızda çalıştırmak için aşağıdaki adımları takip edebilirsiniz:

### Gereksinimler

- Bilgisayarınızda **Python 3.8** veya üzeri bir sürümün kurulu olduğundan emin olun.
- **Pygame** kütüphanesinin yüklü olması gerekmektedir.

### 1. Kütüphaneleri Yükleme

Terminal veya PowerShell penceresini açarak aşağıdaki komutla Pygame'i yükleyin:

```bash
pip install pygame
```

### 2. Oyunu Başlatma

Proje dizinine gidin ve `main.py` dosyasunu çalıştırın:

```bash
python main.py
```

---

## 🧪 Gelişmiş Oyun Mekanikleri Hakkında Notlar

- **Zamanlayıcılar (Timers):** Oyundaki mermi süreleri, kalkan yenilenmesi ve Boss saldırıları `pygame.time.get_ticks()` milisaniye referans alınarak saniyeye bağlı yürütülür. Bu sayede kare hızı (FPS) dalgalansa dahi oyun süreleri bozulmaz.
- **Ekran Sarsıntısı (Screen Shake):** Bomba patladığında veya büyük hasarlar alındığında `game_manager.py` kameraya rastgele küçük ofsetler ekleyerek ekranda sarsıntı efekti yaratır ve vuruş hissini güçlendirir.
- **Bomba Alan Hasarı:** Sağ tıkla bırakılan bombalar belirli bir süre sonra patlar ve dairesel bir etki alanı (`BOMBA_MENZILI`) içindeki tüm düşmanlara büyük hasarlar verir.

---
