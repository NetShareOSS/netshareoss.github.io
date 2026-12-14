# Log Perubahan

## 2.9.0 - 2026-12-14

Lihat siapa yang terhubung ke host Anda.

- New: Peta perangkat: saat hosting, layar server menampilkan radar bergaya AirDrop dengan perangkat Anda di tengah dan setiap perangkat yang terhubung di sekelilingnya, masing-masing dengan nama, ikon platform, dan lencana enkripsi. Perangkat yang tidak aktif akan memudar, dan yang terputus akan hilang dari peta. Ketuk perangkat untuk melihat platform, alamat, status enkripsi, waktu terhubung, dan aktivitas terakhirnya, serta beralih antara peta dan log permintaan kapan saja.
- New: Nama perangkat: pilih nama yang dilihat perangkat lain untuk Anda di Pengaturan. Secara default, ini adalah nama perangkat Anda sendiri.
- Improved: Perangkat yang menjalankan Netshare versi lama tetap muncul di peta, berdasarkan alamat; perbarui kedua sisi untuk melihat nama dan platform.

## 2.8.0 - 2026-12-08

Bagikan Wi-Fi Anda, dan Netshare dalam 9 bahasa.

- New: Bagikan Wi-Fi (Premium): tampilkan kode QR Wi-Fi standar sehingga ponsel lain dapat bergabung ke jaringan dengan satu pemindaian. Nama jaringan diisi otomatis, kata sandi hanya ditanyakan sekali dan dapat disimpan dengan aman di perangkat ini. Gratis di desktop, karena Premium tidak dijual di sana.
- New: Netshare kini tersedia dalam 9 bahasa: Inggris, Turki, Arab, Indonesia, Korea, Rusia, Jerman, Portugis Brasil, dan Vietnam. Aplikasi mengikuti bahasa sistem, dan Anda dapat memilih bahasa di Pengaturan. Tata letak kanan-ke-kiri didukung.
- Improved: Bilah aplikasi menyesuaikan layar sempit: status koneksi dipersingkat alih-alih meluap, dan Premium, Bagikan Wi-Fi, serta Pengaturan dipindahkan ke menu di layar kecil.
- Improved: Privasi: analitik pihak ketiga dan perekaman sesi telah dihapus, dan laporan kesalahan tidak lagi menyertakan nama perangkat atau alamat LAN.
- Fixed: Kesalahan tata letak pada header daftar file telah diperbaiki.

## 2.6.1 - 2026-11-18

Perbaikan navigasi, koneksi, dan ketersediaan.

- Fixed: Gestur geser untuk kembali (iOS) dan kembali prediktif (Android) kini berfungsi lagi di semua layar.
- Improved: Layar pembelian Premium kini terbuka sebagai panel bawah yang dapat Anda geser ke bawah untuk menutupnya.
- Fixed: Konten tidak lagi tertutup oleh bilah navigasi sistem Android.
- Fixed: Layar koneksi kini otomatis mengisi subnet dari IP LAN perangkat Anda, dan mengabaikan alamat VPN, seluler, serta Wi-Fi Direct.
- Fixed: Netshare kini tersedia di Google Play untuk perangkat tanpa perangkat keras Wi-Fi.

## 2.6.0 - 2026-11-17

Enkripsi end-to-end untuk setiap transfer.

- New: Enkripsi end-to-end: semua lalu lintas antara klien dan server disalurkan melalui kanal X25519 + ChaCha20-Poly1305.
- New: Verifikasi perangkat yang Anda hubungkan: kode QR memuat sidik jari kunci server, dan koneksi manual dikonfirmasi dengan kode 6 digit.
- New: Indikator status enkripsi, dengan peringatan yang jelas saat koneksi beralih ke HTTP tanpa enkripsi untuk perangkat dengan versi lama.
- New: Pembelian Premium untuk menghapus iklan.
- New: Bagian Tentang di Pengaturan, dengan tautan ke log perubahan ini.
- Improved: Berbagi papan klip kini menggunakan long-polling alih-alih polling setiap 1,5 detik, sehingga sinkronisasi lebih cepat dan lalu lintas jaringan lebih sedikit.

## 2.5.1 - 2026-10-24

Alamat terakhir dan perbaikan platform.

- New: Alamat yang pernah terhubung: tambahkan, gunakan kembali, dan hapus server yang pernah Anda hubungkan sebelumnya.
- Improved: Versi minimum macOS yang didukung dinaikkan menjadi 12.0.
- Fixed: Crash di iOS 27 telah diperbaiki.
- Fixed: Masalah layanan unduhan dan UI di macOS telah diperbaiki.
- Fixed: Posisi tombol papan klip yang tidak sejajar telah diperbaiki.

## 2.4.5 - 2026-08-26

Berbagi papan klip dan unduhan langsung untuk macOS.

- New: Berbagi papan klip antarperangkat, termasuk tautan yang dapat langsung dibuka.
- New: Unduhan DMG langsung untuk macOS, selain melalui Mac App Store.
- Improved: Penanganan yang lebih baik saat memilih file berukuran sangat besar.
- Improved: Progres unggahan kini disinkronkan antara server dan klien.
- Fixed: Klien iOS kini dapat menerima konten papan klip dari server.
- Fixed: Penandatanganan dan notarisasi DMG macOS telah diperbaiki.

## 2.4.3 - 2026-08-07

Unduhan yang dapat dilanjutkan dan nama file yang lebih andal.

- New: Unduhan yang dapat dilanjutkan menggunakan permintaan HTTP Range.
- Fixed: File dengan nama dan URL yang menggunakan percent-encoding kini terunduh dengan benar.

## 2.4.0 - 2026-07-19

Transfer lebih cepat, perlindungan PIN, dan koneksi yang lebih cerdas.

- New: Batalkan dan coba lagi unggahan; server menampilkan status file yang masuk.
- New: Autentikasi dengan kode PIN.
- New: Alamat IP terdeteksi secara otomatis, dengan alamat terakhir yang disimpan sebagai cadangan.
- Improved: Kecepatan transfer meningkat secara signifikan.

## 2.3.3 - 2026-05-26

Akses penyimpanan Android dan penyempurnaan desktop.

- Improved: Mode server di Android kini menggunakan Storage Access Framework.
- Improved: Server hanya menampilkan dialog terbaru saat membuka file teks.
- Fixed: Penanganan izin foto dan video disesuaikan dengan kebijakan Google Play.

## 2.3.0 - 2026-03-14

Pengunduh baru, progres unggahan, dan izin macOS.

- New: Persentase progres unggahan.
- Improved: Ikon aplikasi baru.
- Improved: Beralih ke file_saver_ffi untuk menyimpan file di klien maupun server.
- Improved: Pemeriksaan izin macOS dengan dialog panduan.
- Fixed: Pemfilteran jenis file pada pemilih file iOS telah diperbaiki.

## 2.2.0 - 2026-01-17

Kirim teks antarperangkat.

- New: Kirim teks antarperangkat, dengan dukungan salin untuk konten teks di server.
- New: Dukungan baki sistem (system tray) di desktop.
- Improved: Kompatibel dengan Flutter 3.38; Gradle Android dimigrasikan ke Kotlin DSL.
- Fixed: Overlay QR tidak lagi terpotong di tepi kanan.

## 2.1.0 - 2023-08-12

Rilis iOS dan UI Flutter 3.10.

- New: Rilis iOS.
- New: UI Flutter 3.10: pegangan seret pada panel bawah di daftar file, serta search anchor.
- Fixed: Pengunduhan file yang namanya mengandung spasi di iOS telah diperbaiki.
- Fixed: Status unduhan yang tidak diperbarui di iOS telah diperbaiki.
- Fixed: Pemilihan file media dalam mode klien di iOS telah diperbaiki.
- Fixed: Crash saat membagikan file sebagai server di iOS telah diperbaiki.

## 2.0.0

Windows dan Linux, mode klien dan server.

- New: Rilis Windows dan Linux.
- New: Beralih antara mode Klien dan Server.
- New: Terhubung dengan memindai kode QR.
- New: Seret dan lepas file di layar unggah.
- New: Ikon jenis file, status file, dan waktu aktif server.
- Fixed: URL file yang salah, status yang tidak valid saat beralih ke mode Klien, dan tampilan meluap (overflow) saat mengubah ukuran jendela desktop telah diperbaiki.
