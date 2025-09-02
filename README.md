# Snake 🐍 (Python + Pygame)

Pequeño juego **Snake** desarrollado en **Python** con **Pygame**.  
Incluye música de fondo, efectos de sonido y detección de colisiones.  

## 🎮 Cómo se juega
- **Flechas** → mover la serpiente
- **Enter** → reiniciar al perder
- **Esc** → salir del juego

## 🎥 Demo
![Snake Demo](screenshots/demo.gif)

## 🖼️ Capturas
### En juego
![Gameplay](screenshots/screenshot.png)

### Al perder
![Game Over](screenshots/screenshot2.png)

## 🧰 Tecnologías
- Python 3.12
- Pygame

## ▶️ Ejecutar en local (dev)
```bash
# Crear y activar entorno virtual
python -m venv venv
venv\Scripts\activate   # En Windows
source venv/bin/activate # En Linux/Mac

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar
python Snake.py
```

## 📦 Crear ejecutable (.exe) en Windows
Requiere [PyInstaller](https://pyinstaller.org/):

```bash
pip install pyinstaller

# Versión un solo archivo
pyinstaller --onefile --windowed --name Snake --add-data "resources;resources" Snake.py

# Versión en carpeta (más estable)
pyinstaller --onedir --windowed --name Snake --add-data "resources;resources" Snake.py
```

El ejecutable se generará en la carpeta `dist/`.



## 📝 Licencia
Proyecto publicado bajo licencia **MIT**.  
Puedes usarlo, modificarlo y compartirlo libremente.
