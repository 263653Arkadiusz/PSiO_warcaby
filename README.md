# PSiO_warcaby
Automatyczna analiza strategii i błędów graczy w warcaby na podstawie nagrania z kamery.

## Wymagania i technologie
* **Środowisko:** Python 3.14
* **Źródło obrazu:** DroidCam (strumień wideo przez HTTP do OpenCV) lub lokalne pliki wideo https://droidcam.app/
* **Wizja komputerowa i detekcja obiektów:** `opencv-python`, `numpy` (kalibracja kamery, homografia, detekcja krawędzi oraz klasyfikacja pionków na podstawie koloru, tekstury i kształtu w obrębie pól). *Jak nie będzie działać: biblioteka `ultralytics` (YOLO).*
* **Logika gry i silnik:** `pydraughts` (rekonstrukcja partii, ocena ruchów, wykrywanie błędów)
* **Analiza danych, ML i raportowanie:** `pandas`, `scikit-learn` (klasyfikacja stylu gry, metryki precision/recall/F1), `matplotlib` (wykresy), `fpdf2` i `pylatex` (generowanie raportu PDF)
* **Interfejs podglądu (GUI):** `pygame` (podgląd na żywo, wizualizacja etapów przetwarzania obrazu i prezentacja wyników)