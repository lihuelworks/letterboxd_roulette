# Letterboxd Watchlist Scraper & Random Picker

Python script to scrape a user's public Letterboxd watchlist, save all movies to JSON, and pick a random movie to watch.

---

## 🇬🇧 English Instructions

### What does this do?

This tool helps you when you can't decide what movie to watch from your Letterboxd watchlist! It:
1. Downloads your entire watchlist from Letterboxd
2. Saves it to a file on your computer
3. Randomly picks one movie for you to watch

### What you need before starting

1. **Python installed** on your computer
   - Download from [python.org](https://www.python.org/downloads/)
   - During installation, check "Add Python to PATH"
   
2. **A public Letterboxd watchlist**
   - Make sure your watchlist is not private

### First-time setup (do this once)

1. Open PowerShell (Windows) or Terminal (Mac/Linux)
2. Navigate to this folder:
   ```powershell
   cd path\to\letterboxd_watchlist
   ```
3. Install the required tools:
   ```powershell
   pip install -r requirements.txt
   ```

### How to use it

**Option 1: Download your watchlist and pick a random movie**
```powershell
python watchlist_scraper.py YOUR_USERNAME
```
Replace `YOUR_USERNAME` with your Letterboxd username.

**Option 2: Just pick a random movie (if you already downloaded your watchlist)**
```powershell
python watchlist_scraper.py YOUR_USERNAME --pick
```
This is faster because it doesn't need to download anything!

**Option 3: Just download/update your watchlist (don't pick a movie yet)**
```powershell
python watchlist_scraper.py YOUR_USERNAME --download
```

### Example

If your Letterboxd username is "johnsmith":
```powershell
python watchlist_scraper.py johnsmith
```

You'll see something like:
```
📽️  Letterboxd user: johnsmith
📥 Downloading watchlist...
✅ Saved 42 movies to: johnsmith_watchlist.json
🎬 Random movie from watchlist:
   Title: The Matrix (1999)
   URL: https://letterboxd.com/film/the-matrix/
```

---

## 🇪🇸 Instrucciones en Español

### ¿Qué hace esta herramienta?

Esta herramienta te ayuda cuando no podés decidir qué película ver de tu lista de Letterboxd. Hace lo siguiente:
1. Descarga toda tu lista de películas pendientes de Letterboxd
2. La guarda en un archivo en tu computadora
3. Elige una película al azar para que veas

### Qué necesitás antes de empezar

1. **Python instalado** en tu computadora
   - Descargalo de [python.org](https://www.python.org/downloads/)
   - Durante la instalación, marcá la opción "Add Python to PATH"
   
2. **Una lista pública en Letterboxd**
   - Asegurate de que tu lista no sea privada

### Configuración inicial (hacelo una sola vez)

1. Abrí PowerShell (Windows) o Terminal (Mac/Linux)
2. Navegá a esta carpeta:
   ```powershell
   cd ruta\a\letterboxd_watchlist
   ```
3. Instalá las herramientas necesarias:
   ```powershell
   pip install -r requirements.txt
   ```

### Cómo usarlo

**Opción 1: Descargar tu lista y elegir una película al azar**
```powershell
python watchlist_scraper.py TU_USUARIO
```
Reemplazá `TU_USUARIO` con tu nombre de usuario de Letterboxd.

**Opción 2: Solo elegir una película al azar (si ya descargaste tu lista antes)**
```powershell
python watchlist_scraper.py TU_USUARIO --pick
```
¡Esto es más rápido porque no necesita descargar nada!

**Opción 3: Solo descargar/actualizar tu lista (sin elegir película todavía)**
```powershell
python watchlist_scraper.py TU_USUARIO --download
```

### Ejemplo

Si tu usuario de Letterboxd es "juanperez":
```powershell
python watchlist_scraper.py juanperez
```

Vas a ver algo como esto:
```
📽️  Letterboxd user: juanperez
📥 Downloading watchlist...
✅ Saved 42 movies to: juanperez_watchlist.json
🎬 Random movie from watchlist:
   Title: The Matrix (1999)
   URL: https://letterboxd.com/film/the-matrix/
```

---

## Technical Details / Detalles Técnicos

### Features

- 📥 Scrape entire watchlist from Letterboxd (handles pagination automatically)
- 💾 Save watchlist to JSON file for offline access
- 🎲 Pick a random movie from your watchlist
- 🔄 Works with username or full watchlist URL

## Installation

```powershell
# Install dependencies
pip install -r requirements.txt
```

## Usage

### Advanced Usage / Uso Avanzado

**Download watchlist and pick a random movie (default behavior)**
```powershell
python watchlist_scraper.py USERNAME
```

**Just download/update the watchlist**
```powershell
python watchlist_scraper.py USERNAME --download
```

**Pick random movie from existing JSON (no download)**
```powershell
python watchlist_scraper.py USERNAME --pick
```

**Use full URL instead of username**
```powershell
python watchlist_scraper.py https://letterboxd.com/USERNAME/watchlist/
```

**Save to specific directory**
```powershell
python watchlist_scraper.py USERNAME --output-dir ./data
```

### Output / Archivo de Salida

The script saves a JSON file named `{username}_watchlist.json` with structure:

```json
{
  "username": "yourname",
  "count": 42,
  "movies": [
    {
      "title": "The Matrix",
      "year": "1999",
      "slug": "the-matrix",
      "url": "https://letterboxd.com/film/the-matrix/"
    }
  ]
}
```

### Notes / Notas

- ✅ Requires public watchlist / Requiere lista pública (won't work for private accounts / no funciona con cuentas privadas)
- 🌐 Scrapes the HTML so may break if Letterboxd changes their page structure / Extrae el HTML así que puede fallar si Letterboxd cambia su estructura
- 📄 Respects pagination and fetches all pages automatically / Respeta la paginación y obtiene todas las páginas automáticamente
- 🤖 Uses a browser-like User-Agent to avoid rate limiting / Usa un User-Agent de navegador para evitar límites de solicitudes
