#wersja pythona
FROM python:3.12-slim

#ustawienie folder robiczy wewnątrz kontenera
WORKDIR /app

#kopiowanie pliku z zależnościami
COPY requirements.txt .

#instalacja zależności
RUN pip install --no-cache-dir -r requirements.txt

#kopiowanie kodu aplikacji
COPY . .

#wystawienie portu 
EXPOSE 8000

#polecenie startowe
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
