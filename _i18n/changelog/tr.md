# Sürüm Notları

## 2.9.0 - 2026-12-14

Sunucunuza kimin bağlı olduğunu görün.

- New: Cihaz haritası: barındırma sırasında sunucu ekranı, ortada sizin cihazınız ve çevresinde bağlı her cihazın adı, platform simgesi ve şifreleme rozetiyle yer aldığı AirDrop tarzı bir radar gösterir. Sessizleşen cihaz solar, bağlantıyı kesen cihaz haritadan ayrılır. Platformunu, adresini, şifreleme durumunu, bağlanma zamanını ve son etkinliğini görmek için bir cihaza dokunun; harita ile istek günlüğü arasında istediğiniz zaman geçiş yapın.
- New: Cihaz adı: diğer cihazların sizin için gördüğü adı Ayarlar'dan seçin. Varsayılan olarak cihazınızın kendi adıdır.
- Improved: Netshare'in eski bir sürümünü çalıştıran cihazlar haritada adresleriyle görünmeye devam eder; adları ve platformları görmek için her iki tarafı da güncelleyin.

## 2.8.0 - 2026-12-08

Wi-Fi'nizi paylaşın; Netshare artık 9 dilde.

- New: Wi-Fi Paylaş (Premium): başka bir telefonun tek taramayla ağa katılabileceği standart bir Wi-Fi QR kodu gösterin. Ağ adı sizin için doldurulur; parola bir kez istenir ve bu cihazda güvenli şekilde hatırlanabilir. Premium'un satılmadığı masaüstünde ücretsizdir.
- New: Netshare artık 9 dil konuşuyor: İngilizce, Türkçe, Arapça, Endonezce, Korece, Rusça, Almanca, Brezilya Portekizcesi ve Vietnamca. Sistem dilinizi izler; Ayarlar'dan da bir dil seçebilirsiniz. Sağdan sola yazılan diller desteklenir.
- Improved: Uygulama çubuğu dar ekranlara sığıyor: bağlantı durumu taşmak yerine kısalıyor; Premium, Wi-Fi Paylaş ve Ayarlar küçük ekranlarda bir menüye taşınıyor.
- Improved: Gizlilik: üçüncü taraf analiz ve oturum kaydı kaldırıldı; hata raporları artık cihaz adını veya LAN adreslerini içermiyor.
- Fixed: Dosya listesi başlığındaki bir yerleşim hatası düzeltildi.

## 2.6.1 - 2026-11-18

Gezinme, bağlantı ve kullanılabilirlik düzeltmeleri.

- Fixed: Geri kaydırma (iOS) ve tahmine dayalı geri (Android) hareketleri artık tüm ekranlarda yeniden çalışıyor.
- Improved: Premium satın alma ekranı artık aşağı kaydırarak kapatabileceğiniz bir alt sayfa olarak açılıyor.
- Fixed: İçerik artık Android sistem gezinme çubuğunun altında kalmıyor.
- Fixed: Bağlantı ekranı artık alt ağı cihazınızın LAN IP adresine göre otomatik dolduruyor; VPN, hücresel ve Wi-Fi Direct adreslerini yok sayıyor.
- Fixed: Netshare artık Wi-Fi donanımı olmayan cihazlar için de Google Play'de kullanılabiliyor.

## 2.6.0 - 2026-11-17

Tüm aktarımlar için uçtan uca şifreleme.

- New: Uçtan uca şifreleme: istemci ile sunucu arasındaki tüm trafik, X25519 + ChaCha20-Poly1305 kanalı üzerinden tünelleniyor.
- New: Kime bağlandığınızı doğrulayın: QR kod, sunucunun anahtar parmak izini içeriyor; manuel bağlantılar ise 6 haneli bir kodla onaylanıyor.
- New: Şifreleme durumu göstergesi; eski sürümü kullanan cihazlar nedeniyle bağlantı şifresiz HTTP'ye geri döndüğünde açık bir uyarı gösteriliyor.
- New: Reklamları kaldırmak için Premium satın alma seçeneği.
- New: Ayarlar'da, bu sürüm notlarına bağlantı içeren Hakkında bölümü.
- Improved: Pano paylaşımı artık her 1,5 saniyede bir sorgulama yerine uzun sorgulama (long-polling) kullanıyor; böylece senkronizasyon daha hızlı, ağ trafiği daha az.

## 2.5.1 - 2026-10-24

Son adresler ve platform düzeltmeleri.

- New: Son bağlanılan adresler: daha önce bağlandığınız sunucuları ekleyin, yeniden kullanın ve kaldırın.
- Improved: macOS için minimum dağıtım hedefi 12.0 sürümüne yükseltildi.
- Fixed: iOS 27'de yaşanan bir çökme giderildi.
- Fixed: macOS sürümündeki indirme hizmeti ve arayüz sorunları giderildi.
- Fixed: Yanlış hizalanmış pano düğmesi düzeltildi.

## 2.4.5 - 2026-08-26

Pano paylaşımı ve macOS için doğrudan indirme.

- New: Cihazlar arasında pano paylaşımı; paylaşılan bağlantılar doğrudan açılabiliyor.
- New: Mac App Store'un yanı sıra macOS için doğrudan DMG indirme seçeneği.
- Improved: Çok büyük dosyaların seçimi artık daha iyi yönetiliyor.
- Improved: Yükleme ilerlemesi artık sunucu ve istemci arasında senkronize ediliyor.
- Fixed: iOS istemcileri artık sunucudan pano içeriğini alabiliyor.
- Fixed: macOS DMG imzalama ve Apple onayı (notarization) süreci düzeltildi.

## 2.4.3 - 2026-08-07

Kaldığı yerden devam eden indirmeler ve daha güvenilir dosya adları.

- New: HTTP Range istekleriyle kaldığı yerden devam edebilen indirmeler.
- Fixed: Yüzde kodlamalı adlara ve URL'lere sahip dosyalar artık doğru şekilde indiriliyor.

## 2.4.0 - 2026-07-19

Daha hızlı aktarımlar, PIN koruması ve daha akıllı bağlantılar.

- New: Yüklemeleri iptal edip yeniden deneyebilirsiniz; sunucu, gelen dosyaların durumunu gösteriyor.
- New: PIN kodu ile kimlik doğrulama.
- New: IP adresi otomatik olarak algılanıyor; algılanamazsa en son kaydedilen adres kullanılıyor.
- Improved: Aktarım hızı önemli ölçüde artırıldı.

## 2.3.3 - 2026-05-26

Android depolama erişimi ve masaüstü iyileştirmeleri.

- Improved: Android'de sunucu modunda artık Storage Access Framework kullanılıyor.
- Improved: Sunucu, bir metin dosyası açılırken yalnızca en son iletişim kutusunu gösteriyor.
- Fixed: Fotoğraf ve video izinlerinin yönetimi Google Play politikasıyla uyumlu hâle getirildi.

## 2.3.0 - 2026-03-14

Yeni indirici, yükleme ilerlemesi ve macOS izinleri.

- New: Yükleme ilerlemesi yüzde olarak gösteriliyor.
- Improved: Yeni uygulama simgesi.
- Improved: Dosyaları hem istemcide hem sunucuda kaydetmek için file_saver_ffi paketine geçildi.
- Improved: macOS izin kontrolü artık yol gösteren bir iletişim kutusuyla yapılıyor.
- Fixed: iOS dosya seçicideki dosya türü filtrelemesi düzeltildi.

## 2.2.0 - 2026-01-17

Cihazlar arasında metin gönderin.

- New: Cihazlar arasında metin gönderin; sunucudaki metin içeriği kopyalanabiliyor.
- New: Masaüstünde sistem tepsisi desteği.
- Improved: Flutter 3.38 ile uyumlu hâle getirildi; Android Gradle yapılandırması Kotlin DSL'e taşındı.
- Fixed: QR katmanı artık sağ kenarda kırpılmıyor.

## 2.1.0 - 2023-08-12

iOS sürümü ve Flutter 3.10 arayüzü.

- New: iOS sürümü yayımlandı.
- New: Flutter 3.10 arayüzü: dosya listesinde alt sayfa sürükleme tutamacı ve arama çubuğu (SearchAnchor).
- Fixed: iOS cihazlarda adında boşluk bulunan dosyaların indirilmesi düzeltildi.
- Fixed: iOS cihazlarda indirme durumunun güncellenmemesi sorunu düzeltildi.
- Fixed: iOS cihazlarda istemci modunda medya dosyası seçme sorunu düzeltildi.
- Fixed: iOS cihazlarda sunucu modunda dosya paylaşırken yaşanan bir çökme giderildi.

## 2.0.0

Windows ve Linux, istemci ve sunucu modları.

- New: Windows ve Linux sürümleri.
- New: İstemci ve Sunucu modları arasında geçiş yapın.
- New: QR kodu tarayarak bağlanın.
- New: Yükleme ekranında dosyaları sürükleyip bırakın.
- New: Dosya türü simgeleri, dosya durumları ve sunucu çalışma süresi.
- Fixed: Yanlış dosya URL'si, İstemci moduna geçerken oluşan hatalı durum ve masaüstü penceresi yeniden boyutlandırılırken oluşan taşma sorunu düzeltildi.
