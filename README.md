# ScreenRecap
Ein Windows-Tool, das im Hintergrund mitschreibt, welche Programme und Spiele du nutzt, und daraus deinen persönlichen Jahresrückblick baut.

## Features
- Erkennt das aktive Programm, auch Microsoft-Store-Apps
- Speichert Nutzungssitzungen lokal in SQLite
- Erkennt Abwesenheit nach 5 Minuten ohne Eingabe
- Zeigt eine Top-Liste der meistgenutzten Programme
- Erkennt Abwesenheit (AFK) nach 5 Minuten ohne Eingabe, ohne das Programm zu verlieren
- Zeigt pro Programm Gesamt-, Aktiv- und AFK-Zeit
- Erkennt Programme, die im Hintergrund Ton abspielen (z. B. Spotify, Browser)
- Misst, wie lange Hintergrund-Programme laufen (z. B. Steam, Discord, Hamachi)

## Installation
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt

## Nutzung
python src/tracker.py   # Tracking starten
python src/report.py    # Auswertung anzeigen

## Datenschutz
Alle Daten bleiben lokal auf deinem PC.