# Änderungsprotokoll

## 2.9.0 - 2026-12-14

Sieh, wer mit deinem Host verbunden ist.

- New: Gerätekarte: Während des Hostens zeigt der Serverbildschirm ein Radar im AirDrop-Stil mit deinem Gerät in der Mitte und jedem verbundenen Gerät darum herum, jeweils mit Name, Plattformsymbol und Verschlüsselungsabzeichen. Ein Gerät, das still wird, blendet aus, und eines, das die Verbindung trennt, verlässt die Karte. Tippe auf ein Gerät, um Plattform, Adresse, Verschlüsselungsstatus, Verbindungszeit und letzte Aktivität zu sehen, und wechsle jederzeit zwischen Karte und Anfrageprotokoll.
- New: Gerätename: Wähle in den Einstellungen den Namen, den andere Geräte für dich sehen. Standardmäßig ist es der eigene Name deines Geräts.
- Improved: Geräte mit einer älteren Netshare-Version erscheinen weiterhin auf der Karte, nach Adresse; aktualisiere beide Seiten, um Namen und Plattformen zu sehen.

## 2.8.0 - 2026-12-08

Teile dein Wi-Fi, und Netshare in 9 Sprachen.

- New: Wi-Fi teilen (Premium): Zeige einen Standard-Wi-Fi-QR-Code, mit dem ein anderes Smartphone per Scan dem Netzwerk beitritt. Der Netzwerkname wird für dich eingetragen, das Passwort wird einmal abgefragt und kann sicher auf diesem Gerät gespeichert werden. Auf dem Desktop kostenlos, wo Premium nicht verkauft wird.
- New: Netshare spricht jetzt 9 Sprachen: Englisch, Türkisch, Arabisch, Indonesisch, Koreanisch, Russisch, Deutsch, brasilianisches Portugiesisch und Vietnamesisch. Die App folgt deiner Systemsprache, und du kannst in den Einstellungen eine Sprache wählen. Layouts von rechts nach links werden unterstützt.
- Improved: Die App-Leiste passt auf schmale Bildschirme: Der Verbindungsstatus wird gekürzt statt überzulaufen, und Premium, Wi-Fi teilen und Einstellungen wandern auf kleinen Bildschirmen in ein Menü.
- Improved: Datenschutz: Drittanbieter-Analysen und Session Replay wurden entfernt, und Fehlerberichte enthalten keinen Gerätenamen und keine LAN-Adressen mehr.
- Fixed: Ein Layoutfehler in der Kopfzeile der Dateiliste wurde behoben.

## 2.6.1 - 2026-11-18

Korrekturen bei Navigation, Verbindung und Verfügbarkeit.

- Fixed: Die Wischgeste zum Zurückgehen (iOS) und die vorausschauende Zurück-Geste (Android) funktionieren wieder auf allen Bildschirmen.
- Improved: Die Premium-Paywall öffnet sich jetzt als Panel von unten, das du zum Schließen nach unten wischen kannst.
- Fixed: Inhalte werden nicht mehr unter der Android-Systemnavigationsleiste angezeigt.
- Fixed: Der Verbindungsbildschirm füllt das Subnetz jetzt anhand der LAN-IP deines Geräts vor und ignoriert VPN-, Mobilfunk- und Wi-Fi-Direct-Adressen.
- Fixed: Netshare ist bei Google Play jetzt auch für Geräte ohne Wi-Fi-Hardware verfügbar.

## 2.6.0 - 2026-11-17

Ende-zu-Ende-Verschlüsselung für jede Übertragung.

- New: Ende-zu-Ende-Verschlüsselung: Der gesamte Datenverkehr zwischen Client und Server läuft durch einen Kanal mit X25519 + ChaCha20-Poly1305.
- New: Prüfe, mit wem du dich verbindest: Der QR-Code enthält den Fingerabdruck des Server-Schlüssels, und manuelle Verbindungen werden mit einem 6-stelligen Code bestätigt.
- New: Anzeige des Verschlüsselungsstatus mit deutlicher Warnung, wenn eine Verbindung bei älteren Gegenstellen auf unverschlüsseltes HTTP zurückfällt.
- New: Premium-Kauf, um Werbung zu entfernen.
- New: Bereich „Über“ in den Einstellungen mit Link zu diesem Änderungsprotokoll.
- Improved: Das Teilen der Zwischenablage nutzt jetzt Long-Polling statt einer Abfrage alle 1,5 Sekunden – für schnellere Synchronisierung und weniger Netzwerklast.

## 2.5.1 - 2026-10-24

Zuletzt verwendete Adressen und Korrekturen für einzelne Plattformen.

- New: Zuletzt verbundene Adressen: Server, mit denen du schon verbunden warst, hinzufügen, wiederverwenden und entfernen.
- Improved: Die macOS-Mindestversion wurde auf 12.0 angehoben.
- Fixed: Ein Absturz unter iOS 27 wurde behoben.
- Fixed: Probleme mit dem Download-Dienst und der Oberfläche unter macOS wurden behoben.
- Fixed: Eine falsch ausgerichtete Zwischenablage-Schaltfläche wurde korrigiert.

## 2.4.5 - 2026-08-26

Teilen der Zwischenablage und direkter Download für macOS.

- New: Zwischenablage zwischen Geräten teilen – Links lassen sich direkt öffnen.
- New: Direkter DMG-Download für macOS, zusätzlich zum Mac App Store.
- Improved: Bessere Handhabung bei der Auswahl sehr großer Dateien.
- Improved: Der Upload-Fortschritt wird jetzt zwischen Server und Client synchronisiert.
- Fixed: iOS-Clients empfangen jetzt Inhalte der Zwischenablage vom Server.
- Fixed: Signierung und Notarisierung des macOS-DMG wurden korrigiert.

## 2.4.3 - 2026-08-07

Fortsetzbare Downloads und zuverlässigere Dateinamen.

- New: Downloads lassen sich jetzt per HTTP Range fortsetzen.
- Fixed: Dateien mit prozentkodierten Namen und URLs werden jetzt korrekt heruntergeladen.

## 2.4.0 - 2026-07-19

Schnellere Übertragungen, PIN-Schutz und intelligentere Verbindungen.

- New: Uploads abbrechen und wiederholen; der Server zeigt den Status eingehender Dateien an.
- New: Authentifizierung per PIN-Code.
- New: Die IP-Adresse wird automatisch erkannt, mit der zuletzt gespeicherten Adresse als Rückfalloption.
- Improved: Deutlich höhere Übertragungsgeschwindigkeit.

## 2.3.3 - 2026-05-26

Android-Speicherzugriff und Feinschliff für den Desktop.

- Improved: Im Server-Modus nutzt Android jetzt das Storage Access Framework.
- Improved: Beim Öffnen einer Textdatei zeigt der Server nur noch den neuesten Dialog an.
- Fixed: Der Umgang mit Foto- und Videoberechtigungen entspricht jetzt den Richtlinien von Google Play.

## 2.3.0 - 2026-03-14

Neuer Downloader, Upload-Fortschritt und macOS-Berechtigungen.

- New: Upload-Fortschritt in Prozent.
- Improved: Neues App-Symbol.
- Improved: Client und Server speichern Dateien jetzt mit file_saver_ffi.
- Improved: Prüfung der macOS-Berechtigungen mit einem Dialog, der dich durch die Freigabe führt.
- Fixed: Die Filterung nach Dateityp in der iOS-Dateiauswahl wurde korrigiert.

## 2.2.0 - 2026-01-17

Texte zwischen Geräten senden.

- New: Texte zwischen Geräten senden, mit Kopierfunktion für Textinhalte auf dem Server.
- New: Unterstützung für die Systemleiste auf dem Desktop.
- Improved: Kompatibel mit Flutter 3.38; die Android-Gradle-Konfiguration wurde auf Kotlin DSL umgestellt.
- Fixed: Das QR-Overlay wird am rechten Rand nicht mehr abgeschnitten.

## 2.1.0 - 2023-08-12

iOS-Version und Oberfläche mit Flutter 3.10.

- New: Veröffentlichung für iOS.
- New: Oberfläche mit Flutter 3.10: Ziehgriff am unteren Panel der Dateiliste und neues Suchfeld (Search Anchor).
- Fixed: Das Herunterladen von Dateien mit Leerzeichen im Namen unter iOS wurde korrigiert.
- Fixed: Der Download-Status wird unter iOS jetzt korrekt aktualisiert.
- Fixed: Die Auswahl von Mediendateien im Client-Modus unter iOS wurde korrigiert.
- Fixed: Ein Absturz beim Freigeben von Dateien im Server-Modus unter iOS wurde behoben.

## 2.0.0

Windows und Linux, Client- und Server-Modus.

- New: Versionen für Windows und Linux.
- New: Wechsel zwischen Client- und Server-Modus.
- New: Verbinden per QR-Code-Scan.
- New: Dateien per Drag-and-drop auf den Upload-Bildschirm ziehen.
- New: Dateityp-Symbole, Dateistatus und Server-Laufzeit.
- Fixed: Falsche Datei-URL, fehlerhafter Zustand beim Wechsel in den Client-Modus und Layout-Überlauf beim Ändern der Desktop-Fenstergröße wurden behoben.
