# Simple Cache Service

Ein minimaler, persistenter Key-Value-Cache-Dienst, implementiert mit Python, FastAPI und LMDB.

## Projektübersicht

Dieses Projekt bietet eine leistungsstarke und leichtgewichtige Lösung für die persistente Datenspeicherung. Es nutzt **FastAPI** für die Bereitstellung einer modernen RESTful-API und **LMDB** (Lightning Memory-Mapped Database) für eine extrem schnelle, dateibasierte Speicherung von Schlüssel-Wert-Paaren. Der Dienst ist darauf ausgelegt, einfach, zuverlässig und effizient zu sein.

## Hauptmerkmale

*   **Persistenz**: Daten werden dauerhaft in einer LMDB-Datenbank gespeichert und überleben Neustarts der Anwendung.
*   **Performance**: Nutzung von LMDB für schnellen Lese- und Schreibzugriff durch Memory-Mapping.
*   **Typsicherheit**: Validierung von Anfragen und Antworten durch Pydantic-Modelle.
*   **Asynchrone Verarbeitung**: Vollständige Unterstützung von `async`/`await` durch FastAPI für hohe Nebenläufigkeit.
*   **Einfache API**: Klare und verständliche REST-Endpunkte für CRUD-Operationen.

## Voraussetzungen

*   Python 3.12 oder höher
*   Ein kompatibles Betriebssystem (Linux, macOS, Windows)

## Installation

Es wird empfohlen, `uv` für das Abhängigkeitsmanagement zu verwenden, da eine `uv.lock` Datei im Projekt enthalten ist. Alternativ kann `pip` verwendet werden.

### Mit uv (Empfohlen)

1.  Stellen Sie sicher, dass `uv` installiert ist.
2.  Installieren Sie die Abhängigkeiten:

    ```bash
    uv sync
    ```

### Mit pip

1.  Erstellen Sie eine virtuelle Umgebung:

    ```bash
    python -m venv .venv
    source .venv/bin/activate  # Unter Linux/macOS
    # .venv\Scripts\activate   # Unter Windows
    ```

2.  Installieren Sie die Abhängigkeiten:

    ```bash
    pip install fastapi[standard] lmdb pydantic uvicorn
    ```

## Verwendung

### Server starten

Starten Sie den Entwicklungsserver mit dem folgenden Befehl:

```bash
uv run uvicorn main:app --reload
```
Bzw. wenn Sie pip verwenden:
```bash
uvicorn main:app --reload
```

Der Server ist standardmäßig unter `http://127.0.0.1:8000` erreichbar.

### API-Dokumentation

Eine interaktive API-Dokumentation (Swagger UI) ist automatisch verfügbar unter:

*   `http://127.0.0.1:8000/docs`

Eine alternative Dokumentation (ReDoc) finden Sie unter:

*   `http://127.0.0.1:8000/redoc`

### Endpunkte

#### Daten speichern

*   **URL**: `/store`
*   **Methode**: `POST`
*   **Beschreibung**: Speichert ein Schlüssel-Wert-Paar im Cache.
*   **Body**:
    ```json
    {
      "key": "string",
      "value": "string"
    }
    ```

#### Daten abrufen

*   **URL**: `/retrieve/{key}`
*   **Methode**: `GET`
*   **Beschreibung**: Ruft den Wert für einen gegebenen Schlüssel ab.
*   **Antwort**:
    ```json
    {
      "key": "string",
      "value": "string"
    }
    ```

#### Daten löschen

*   **URL**: `/delete/{key}`
*   **Methode**: `DELETE`
*   **Beschreibung**: Löscht den Eintrag für den angegebenen Schlüssel.

## Konfiguration

Die Datenbank wird standardmäßig im Verzeichnis `lmdb_data` erstellt. Die maximale Datenbankgröße ist im Code auf 1 GB begrenzt (`cache_manager.py`).

## Lizenz

Dieses Projekt ist unter der **GNU Affero General Public License v3.0 (AGPLv3)** lizenziert.

```text
Copyright (C) 2025

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU Affero General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU Affero General Public License for more details.

You should have received a copy of the GNU Affero General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>.
```
