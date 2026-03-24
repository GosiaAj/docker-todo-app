# Dockerized Todo App (FastAPI + Vue 3 + PostgreSQL)

Projekt prostej aplikacji typu **Fullstack ToDo**, w pełni skonteneryzowanej przy użyciu **Docker Compose**. Aplikacja umożliwia zarządzanie listą zadań (dodawanie, usuwanie, zmiana statusu) z trwałym zapisem w bazie danych.

## Architektura Systemu

Projekt został podzielony na trzy główne warstwy:

1. **Frontend**: Aplikacja SPA zbudowana w **Vue 3** (Vite), podzielona na reaktywne komponenty.
2. **Backend**: REST API oparte na **FastAPI** (Python), wykorzystujące **SQLAlchemy** do komunikacji z bazą.
3. **Database**: Relacyjna baza danych **PostgreSQL 15**.

## Technologie

- **Frontend**: Vue 3 (Composition API), Axios, CSS3 (Flexbox)
- **Backend**: Python 3.11, FastAPI, Pydantic, Uvicorn
- **Baza danych**: PostgreSQL
- **Infrastruktura**: Docker, Docker Compose

## Struktura Projektu

```text
todo-app/
├── backend/            # Serwer FastAPI i logika biznesowa
│   ├── main.py         # Endpointy API i modele bazy danych
│   └── Dockerfile      # Obraz środowiska Python
├── frontend/           # Interfejs użytkownika (Vue.js)
│   ├── src/            # Komponenty (Header, Main, Footer) i App.vue
│   ├── package.json    # Zależności JS
│   └── Dockerfile      # Obraz środowiska Node.js
└── docker-compose.yml  # Orkiestracja wszystkich usług
```

## Uruchomienie Aplikacji

Aby zbudować i uruchomić aplikację, należy użyć polecenia:

```bash
docker-compose up --build
```

Po pomyślnym uruchomieniu, aplikacja będzie dostępna pod adresem:

- **Frontend**: http://localhost:5173
- **API**: http://localhost:8000

## Wyłączenie Aplikacji

Aby zatrzymać i usunąć kontenery, należy użyć polecenia:

```bash
docker-compose down
```
