# Escape From Sivas — Pygame Açıklamaları

Aşağıdaki açıklamalar, derste işlediğimiz PyGame kavramlarını kodlardaki kullanımlarını açıklar.
Her başlıkta konunun kodda nerede geçtiği gösterilir ve mantığı açıklanır.

---

## PyGame Kurulumu ve Yapısı

### `pygame.init()` ve `pygame.mixer.init()`

`settings.py` dosyası import edildiği anda PyGame başlatılır:

```python
# settings.py
pygame.init()          # Tüm PyGame modüllerini başlatır
pygame.mixer.init()    # Ses sistemini ayrıca başlatır
```

**Mantık:** `pygame.init()` tek satırda display, font, ses gibi alt sistemlerin hepsini hazırlar.
`pygame.mixer` ses için ayrı bir alt sistem olduğundan ikisini birlikte çağırmak gerekir.

### `pygame.quit()`

`main.py`'nin en sonunda oyun döngüsü bitince çağrılır:

```python
# main.py
pygame.quit()
```

**Mantık:** Açık olan tüm PyGame pencerelerini ve kaynaklarını temizler; program kapanmadan önce bu çağrı yapılmazsa bellek sızıntısı veya ekranın donması gibi sorunlar çıkabilir.

---

## Oyun Penceresi Oluşturma

### `pygame.display.set_mode()` — Tam Ekran

`core/display.py` içinde masaüstü çözünürlüğü okunup tam ekran açılır:

```python
info = pygame.display.Info()
w, h = info.current_w, info.current_h
ekran = pygame.display.set_mode((w, h), pygame.FULLSCREEN)
```

**Mantık:** `pygame.FULLSCREEN` bayrağı pencereyi tam ekran modunda açar.
`pygame.display.Info()` kullanıcının monitör çözünürlüğünü dinamik olarak alır; böylece her bilgisayarda doğru boyutta açılır.

### `pygame.display.set_caption()`

```python
pygame.display.set_caption("Escape From Sivas")
```

**Mantık:** Pencere başlık çubuğuna oyunun adını yazar.

### `pygame.time.Clock()`

```python
saat = pygame.time.Clock()
```

**Mantık:** FPS kontrolü için bir saat nesnesi oluşturur. Sonraki bölümde bu saat `tick()` ile kullanılır.

---

## Ana Oyun Döngüsü

### Oyun Döngüsü (Game Loop)

`main.py`'deki `while state.calisiyor:` bloğu oyunun kalbidir:

```python
while state.calisiyor:
    display.saat.tick(settings.FPS)   # FPS sınırla
    state.su_an = pygame.time.get_ticks()

    for event in pygame.event.get():   # Olayları oku
        ...

    oyun_mantigini_isle(state)         # Mantık
    oyun_ekranini_ciz(state)           # Çizim

    pygame.display.flip()              # Ekranı güncelle
```

**Mantık:** Her döngü adımı bir "kare" (frame) üretir. Sıra şudur: **giriş → güncelle → çiz → ekrana bas**. Bu döngü `state.calisiyor = False` olana kadar devam eder.

### `saat.tick(FPS)` — FPS Kontrolü

```python
display.saat.tick(settings.FPS)   # settings.FPS = 90
```

**Mantık:** İki kare arasında en az `1000/120 ≈ 8 ms` bekler. Oyunun tüm bilgisayarlarda aynı hızda çalışmasını sağlar.

### `pygame.time.get_ticks()`

```python
state.su_an = pygame.time.get_ticks()
```

**Mantık:** PyGame başlatıldığından bu yana geçen süreyi **milisaniye** olarak döndürür.
Bomba bekleme süresi, kalkan yenileme, boss yeteneği gibi **zamanlayıcılar** hep bu değeri referans alır.
Örnek (`player.py`):

```python
if su_an - self.son_bomba_zamani >= self.bomba_bekleme_suresi:
    # bomba hazır
```

### `pygame.display.flip()`

```python
pygame.display.flip()
```

**Mantık:** Arka tamponda hazırlanan tüm çizimi ekrana tek seferde basar. Bunu yapmadan ekranda hiçbir şey görünmez.

---

## Temel Çizim İşlemleri

### RGB Renk Sistemi

`settings.py` içindeki tüm renkler RGB tuple olarak tanımlıdır:

```python
KIRMIZI  = (231,  76,  60)
YESIL    = (46,  204, 113)
SARI     = (241, 196,  15)
```

**Mantık:** PyGame'de her renk `(kırmızı, yeşil, mavi)` formatında 0–255 aralığında üç sayıdan oluşur.

### `pygame.draw.circle()` — Daire Çizimi

Bomba menzili göstergesi ve patlama efekti için kullanılır:

```python
# game_manager.py — bomba menzil dairesi
pygame.draw.circle(surf, renk, (r, r), r, 2)

# projectiles.py — Patlama efekti iç ve dış daireler
pygame.draw.circle(self.image, (255, 69, 0, 150), (r, r), self.mevcut_yaricap)
pygame.draw.circle(self.image, (255, 215, 0, 200), (r, r), int(self.mevcut_yaricap * 0.7))
```

**Mantık:** Son parametre çizgi kalınlığıdır; `0` verilirse dolu daire çizilir, `2` gibi pozitif bir sayı verilirse sadece kenar çizilir.

### `pygame.draw.rect()` — Dikdörtgen Çizimi

Placeholder görseller ve hasar barları için kullanılır (`asset_manager.py`, `ui/widgets.py`):

```python
pygame.draw.rect(surf, settings.SIYAH, (0, 0, boyut[0], boyut[1]), 2)
```

### `Surface.fill()` — Yüzeyi Boyama

Ekranı her kare temizlemek için:

```python
display.ekran.fill(settings.SIYAH)
```

**Mantık:** Her kare başında ekran siyaha boyanır; bu olmazsa önceki karedeki görüntüler üst üste birikerek "hayalet" iz bırakır.

---

## Event Sistemi

### Olay Kuyruğu — `pygame.event.get()`

```python
for event in pygame.event.get():
    if event.type == pygame.QUIT:
        state.calisiyor = False
    if event.type == pygame.KEYDOWN:
        ...
```

**Mantık:** PyGame, kullanıcı eylemlerini (tuş basma, pencere kapatma) bir kuyruğa ekler.
`pygame.event.get()` bu kuyruktaki tüm olayları alır ve siler.
Her olay bir `type` (tür) alanına sahiptir; biz bu türe göre ne yapacağımıza karar veririz.

### Olay Türleri

| Kod                      | Anlamı                 |
| ------------------------ | ---------------------- |
| `pygame.QUIT`            | Pencere kapatma butonu |
| `pygame.KEYDOWN`         | Bir tuşa basıldı       |
| `pygame.KEYUP`           | Tuş bırakıldı          |
| `pygame.MOUSEBUTTONDOWN` | Fare tuşuna basıldı    |

---

## Klavye Girdileri

### `pygame.KEYDOWN` — Tek Seferlik Tuş Olayı

ESC tuşuyla menüler arası geçiş için kullanılır (`main.py`):

```python
if event.type == pygame.KEYDOWN:
    if event.key == pygame.K_ESCAPE:
        if state.oyun_durumu == "OYUN":
            state.oyun_durumu = "MENU"
```

**Mantık:** `KEYDOWN` sadece tuşa **ilk basıldığında** bir kez tetiklenir. Tek seferlik eylemler (menü geçişi, bomba) için uygundur.

### `pygame.key.get_pressed()` — Sürekli Tuş Kontrolü

Oyuncu hareketi için her kare kontrol edilir (`player.py`):

```python
tuslar = pygame.key.get_pressed()
if tuslar[pygame.K_a]: dx -= 1; self.yon = "sol"
if tuslar[pygame.K_d]: dx += 1; self.yon = "sag"
if tuslar[pygame.K_w]: dy -= 1; self.yon = "arka"
if tuslar[pygame.K_s]: dy += 1; self.yon = "on"
```

**Mantık:** `get_pressed()` **o an basılı tutulan** tüm tuşların listesini döndürür.
Hareket için `KEYDOWN` değil, bu yöntem kullanılır çünkü oyuncu tuşu basılı tuttuğu sürece sürekli hareket etmelidir.

### Çapraz Hareket Normalizasyonu

```python
if dx != 0 or dy != 0:
    uzunluk = math.hypot(dx, dy)
    dx = (dx / uzunluk) * self.hareket_hizi
    dy = (dy / uzunluk) * self.hareket_hizi
```

**Mantık:** W+D aynı anda basılırsa çapraz yönde hareket edilir.
Fakat çapraz hareketin uzunluğu `√2 ≈ 1.41` olduğundan düz hareketten %41 daha hızlı olurdu.
Vektörü normalize edip `hareket_hizi` ile çarparak tüm yönlerde eşit hız sağlanır.

---

## Fare Girdileri

### `pygame.mouse.get_pressed()` — Fare Tuşu Durumu

Sol tık ateş etme, sağ tık bomba için:

```python
mouse_tuslar = pygame.mouse.get_pressed()
if mouse_tuslar[0]:   # sol tık — ateş et
    ...
if mouse_tuslar[2]:   # sağ tık — bomba
    ...
```

**Mantık:** `[0]` sol, `[1]` orta, `[2]` sağ tuşu temsil eder. `True` ise o an basılı tutuluyordur.

### `pygame.mouse.get_pos()` — Fare Konumu

Merminin hedef noktasını hesaplamak için:

```python
mx, my = pygame.mouse.get_pos()
dunya_mx = mx + state.kamera_x   # ekran koordinatını dünya koordinatına çevir
dunya_my = my + state.kamera_y
```

**Mantık:** Fare konumu her zaman **ekran koordinatında** gelir (sol üst köşe 0,0).
Kamera kaymış olabileceğinden `kamera_x/y` eklenerek **dünya koordinatına** dönüştürülür.

---

## Hareket Mekaniği

### Hız ve Yön (Vektörle Hareket)

Yaratık ve Boss'un oyuncuya doğru yürümesi trigonometriyle hesaplanır (`enemies.py`):

```python
aci = math.atan2(oyuncu_pos[1] - self.rect.centery,
                 oyuncu_pos[0] - self.rect.centerx)
self.rect.x += math.cos(aci) * self.hiz
self.rect.y += math.sin(aci) * self.hiz
```

**Mantık:** `atan2` iki nokta arasındaki açıyı radyan cinsinden hesaplar.
`cos(açı)` yatay bileşeni, `sin(açı)` dikey bileşeni verir.
Hızla çarpılınca sprite her kare bu yönde ilerler.

### Sınır Kontrolü

Oyuncunun haritanın dışına çıkmaması için:

```python
if dx != 0 and 0 < self.rect.left + dx and self.rect.right + dx < settings.HARITA_GENISLIK:
    self.rect.x += dx
if dy != 0 and 0 < self.rect.top + dy and self.rect.bottom + dy < settings.HARITA_YUKSEKLIK:
    self.rect.y += dy
```

**Mantık:** Hareket uygulanmadan önce yeni konumun harita sınırları içinde kalıp kalmayacağı kontrol edilir.
`rect.left/right/top/bottom` sprite'ın kenar koordinatlarını verir.

### Mermi Sınır Kontrolü

```python
if (self.rect.right < 0 or self.rect.left > settings.HARITA_GENISLIK
        or self.rect.bottom < 0 or self.rect.top > settings.HARITA_YUKSEKLIK):
    self.kill()
```

**Mantık:** Haritanın dışına çıkan mermi `kill()` ile sprite grubundan silinir, bellek boşa harcanmaz.

---

## Görsel Dosyaları

### `pygame.image.load()` ve `.convert_alpha()`

`core/asset_manager.py` içinde tüm görseller bu şekilde yüklenir:

```python
img = pygame.image.load(img_path(kategori, dosya_adi)).convert_alpha()
```

**Mantık:**

- `pygame.image.load()` dosyayı okur ve bir `Surface` nesnesine çevirir.
- `.convert_alpha()` yüzeyi ekranın piksel formatına dönüştürür **ve şeffaflığı (alpha kanalını) korur**. Bu dönüşüm yapılmazsa her `blit` işlemi çok daha yavaş çalışır.

### `pygame.transform.scale()` — Boyut Ayarlama

Yüklenen her görsel `settings.py`'daki boyut sabitine göre ölçeklenir:

```python
return pygame.transform.scale(img, boyut)   # örn. boyut = (100, 100)
```

**Mantık:** Dosyadaki orijinal piksel boyutu ne olursa olsun, oyundaki tutarlı boyuta getirilir.

### `Surface.blit()` — Ekrana Çizme

`game_manager.py` içinde her sprite ekrana şöyle çizilir:

```python
display.ekran.blit(sprite.image, (sprite.rect.x - cam_x, sprite.rect.y - cam_y))
```

**Mantık:** `blit(kaynak, konum)` bir yüzeyi başka bir yüzeyin üzerine yapıştırır.
`cam_x/cam_y` çıkarılarak dünya koordinatından ekran koordinatına geçilir (kamera sistemi).

---

## Görsel Manipülasyonu

### `pygame.transform.scale()` — Boyut Değiştirme

Arka plan görseli harita boyutuna, ikonlar sabit boyuta ölçeklenir:

```python
img_zemin = pygame.transform.scale(img_zemin, (settings.HARITA_GENISLIK, settings.HARITA_YUKSEKLIK))
```

### `pygame.transform.rotate()` — Döndürme

Boss lazeri fırlatıldığında lazer yüzeyi oyuncuya bakacak şekilde döndürülür (`enemies.py`):

```python
self.image = pygame.transform.rotate(surf, math.degrees(-self.aci))
```

**Mantık:** `rotate()` dereceyle çalışır, `math.atan2` radyan döndürür.
Bu yüzden `math.degrees()` ile dönüşüm yapılır. Eksi işareti PyGame'in Y ekseninin aşağı doğru büyümesinden kaynaklanır.

### `pygame.Surface(boyut, pygame.SRCALPHA)` — Şeffaf Yüzey

Bomba menzil göstergesi ve lazer için şeffaf yüzeyler oluşturulur:

```python
surf = pygame.Surface((r * 2, r * 2), pygame.SRCALPHA)
```

**Mantık:** `pygame.SRCALPHA` bayrağı yüzeyin alfa (şeffaflık) kanalını aktif eder.
Böylece renk tanımındaki 4. değer (örn. `(0, 255, 0, 60)`) şeffaflığı kontrol eder; `0` tamamen saydam, `255` tamamen opaktır.

---

## Sprite Sınıfı

### `pygame.sprite.Sprite` — Temel Sprite

`Oyuncu`, `Yaratik`, `Boss`, `Mermi`, `Patlama`, `Sandik` sınıfları hepsi bu sınıftan türer:

```python
class Oyuncu(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = ...   # zorunlu: görsel
        self.rect  = self.image.get_rect()   # zorunlu: konum/boyut
```

**Mantık:** `pygame.sprite.Sprite` iki şeyi zorunlu kılar: `self.image` (çizilecek yüzey) ve `self.rect` (konumu ve boyutu tutan dikdörtgen).
Bu standart sayesinde tüm sprite'lar aynı fonksiyonlarla (güncelleme, çarpışma, çizim) yönetilebilir.

### `update()` Metodu

Her sprite kendi güncelleme mantığını `update()` içinde barındırır:

```python
# player.py
def update(self):
    tuslar = pygame.key.get_pressed()
    # hareket, animasyon, kalkan yenileme...

# projectiles.py
def update(self):
    self.rect.x += int(self.dx)
    self.rect.y += int(self.dy)
    if harita_disi: self.kill()
```

**Mantık:** `sprite_grubu.update()` çağrıldığında gruptaki her sprite'ın `update()` metodu otomatik çağrılır.

### `self.kill()` — Sprite'ı Sil

```python
self.kill()   # Mermi, Yaratik, BossLazer içinde kullanılır
```

**Mantık:** Sprite'ı içinde bulunduğu tüm gruplardan çıkarır. Bir sonraki kare bellekten temizlenir. Grubu elle düzenlemek yerine bu metot kullanmak daha güvenlidir.

### `pygame.mask.from_surface()` — Piksel Maskesi

Oyuncu, yaratık ve boss için hassas çarpışma maskesi oluşturulur:

```python
self.mask = pygame.mask.from_surface(self.image)
```

**Mantık:** Dikdörtgen çarpışma yerine görselin saydam olmayan piksellerine göre çarpışma kontrolü yapar. Böylece karakter köşesine değil, gerçekten üzerine gelindiğinde hasar alır.

---

## Sprite Grupları

### `pygame.sprite.Group()`

`game/state.py` içinde oyunun tüm nesneleri gruplara ayrılmıştır:

```python
self.tum_sprite_grubu = pygame.sprite.Group()   # çizim için hepsi
self.mermiler         = pygame.sprite.Group()   # çarpışma kontrolü
self.yaratiklar       = pygame.sprite.Group()   # çarpışma + güncelleme
self.boss_grubu       = pygame.sprite.Group()
self.efektler         = pygame.sprite.Group()   # patlama efektleri
# ...ve diğerleri
```

**Mantık:** Her sprite gruba `.add()` ile eklenir. Grup, içindeki sprite'ları listeler; böylece toplu güncelleme ve çarpışma kontrolü tek satırla yapılır.

### Toplu Güncelleme

```python
state.mermiler.update()
state.efektler.update()
state.boss_yetenekleri.update()
```

**Mantık:** Grup içindeki her sprite'ın `update()` metodunu çağırır. Manuel döngü yazmaya gerek kalmaz.

### `grup.empty()` — Grubu Temizleme

Oyun sıfırlanırken tüm gruplar temizlenir:

```python
for grup in (state.tum_sprite_grubu, state.mermiler, state.yaratiklar, ...):
    grup.empty()
```

**Mantık:** Tüm sprite'ları gruptan çıkarır; böylece bir önceki oyunun nesneleri yeni oyuna karışmaz.

---

## Rect Sınıfı ve Çarpışma

### `pygame.Rect` — Konum ve Boyut

Her sprite'ın `rect` niteliği pozisyonu ve boyutu tutar:

```python
self.rect = self.image.get_rect()
self.rect.center = (settings.HARITA_GENISLIK // 2, settings.HARITA_YUKSEKLIK // 2)

# Yaratık spawn — kenar tespiti için özel nokta atamaları:
self.rect.midbottom = (x, cam_y)
self.rect.midtop    = (x, cam_y + settings.EKRAN_YUKSEKLIK)
```

**Mantık:** `Rect` nesnesi üzerinde `center`, `topleft`, `midbottom` gibi özellik atamaları sprite'ı istenen noktadan hizalar.
Örneğin `rect.midbottom = (x, y)` sprite'ın alt-orta noktasını o koordinata koyar.

---

## Sprite Çarpışma Fonksiyonları

### `pygame.sprite.spritecollide()` — Tek Sprite ile Grup

Sandık, kayısı ve EXP toplama, ayrıca oyuncuya yaratık çarpması:

```python
# Sandık topla (çarptığında sandığı gruptan sil)
for s in pygame.sprite.spritecollide(oyuncu, state.sandiklar, True):
    ...

# Yaratıklar oyuncuya değiyor mu? (yaratığı silme)
if pygame.sprite.spritecollide(oyuncu, state.yaratiklar, False, pygame.sprite.collide_mask):
    oyuncu.hasar_al(20, state.ses_acik)
```

**Mantık:**

- 3. parametre `True` ise çarpışan nesneler gruptan **silinir** (toplama için ideal).
- 3. parametre `False` ise sadece çarpışma tespit edilir, nesneler kalır.
- 4. parametre `pygame.sprite.collide_mask` piksel maskesi kullanır (dikdörtgen yerine).

### `pygame.sprite.groupcollide()` — İki Grup Arası

Mermi-yaratık ve mermi-boss çarpışmaları:

```python
vuruslar = pygame.sprite.groupcollide(state.yaratiklar, state.mermiler, False, True)
for yrt, vm in vuruslar.items():
    for m in vm:
        yrt.can -= m.hasar
        if yrt.can <= 0:
            yrt.kill(); state.skor += 1
```

**Mantık:** İki grubun her kombinasyonunu kontrol eder.
`(False, True)` → yaratık kalır, mermi silinir.
Sonuç bir sözlük döner: `{yaratik: [değen_mermiler]}`.

### `pygame.sprite.collide_mask()` — Maske ile Çarpışma

Lazer-oyuncu ve satıcı-oyuncu tespiti:

```python
if pygame.sprite.collide_mask(oyuncu, lazer):
    oyuncu.hasar_al(75, state.ses_acik)

if pygame.sprite.collide_mask(oyuncu, satici):
    state.oyun_durumu = "MARKET"
```

**Mantık:** İki sprite'ın `mask` niteliğindeki opak piksellerin örtüşüp örtüşmediğini kontrol eder.
Dikdörtgen çarpışmadan çok daha hassastır.

---

## Fizik Simülasyonu ve Çarpışma Tepkileri

### Hasar ve Can Sistemi

`player.py` içindeki `hasar_al()` metodu hem can hem kalkan yönetimini yapar:

```python
def hasar_al(self, miktar: int, ses_acik: bool) -> bool:
    if self.hasar_alma_beklemesi <= 0:   # çift hasar koruması
        if self.kalkan > 0:
            self.kalkan -= miktar
            if self.kalkan < 0:
                self.can += self.kalkan   # taşan hasarı cana aktar
                self.kalkan = 0
        else:
            self.can -= miktar
        self.hasar_alma_beklemesi = 60    # 60 frame boyunca tekrar hasar almaz
        return True
    return False
```

**Mantık:** Kalkan önce eriyor, tükenenler cana yansıyor. `hasar_alma_beklemesi` sayacı düşürülerek oyuncunun her kare hasar alması engelleniyor (invincibility frames).

### Kalkan Yenileme (Zamanla İyileşme)

```python
if su_an - self.son_hasar_zamani >= 7000:       # 7 saniye hasar almadıysa
    if su_an - self.son_kalkan_yenileme_zamani >= 1000:   # saniyede bir
        self.kalkan = min(self.maks_kalkan, self.kalkan + 5)
```

**Mantık:** `pygame.time.get_ticks()` ile milisaniye farkı hesaplanarak zaman tabanlı yenileme yapılır. Bu kalıp (son_zaman + bekleme karşılaştırması) kodun her yerinde zamanlayıcı olarak kullanılır.

### Skor ve Sprite Yok Etme

```python
if yrt.can <= 0:
    exp = ExpParcasi(yrt.rect.centerx, yrt.rect.centery)
    state.tum_sprite_grubu.add(exp)
    state.exp_parcalari.add(exp)
    yrt.kill()
    state.skor += 1
```

**Mantık:** Yaratık ölünce önce düştüğü yere EXP parçası bırakılır, sonra `kill()` ile yok edilir ve skor artırılır.

### Kayan Hasar Yazıları

```python
state.kayan_yazilar.append({
    "metin": str(m.hasar), "x": yrt.rect.centerx,
    "y": yrt.rect.top, "sayac": 45, "renk": settings.SARI
})
```

**Mantık:** Çarpışma anında bir sözlük listeye eklenir. Çizim döngüsünde her kare `y -= 1.5` ile yukarı kayar ve `sayac` bitince listeden çıkar.

---
