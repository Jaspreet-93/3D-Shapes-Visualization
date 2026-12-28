# 3D Shapes Explorer Studio

An interactive geometry visualization and calculation studio built with **Python**. Explore 7 common 3D shapes, calculate their **Volume** and **Surface Area** with step-by-step formulas and real-world examples, and interact with them in real time using either:

- **Modern Web Studio** (`web_app.py`) — Flask backend + self-contained interactive 3D HTML5 Canvas frontend (works offline, zero external CDN dependencies) at `http://127.0.0.1:5050`.
- **Desktop Studio** (`main.py`) — Dark-themed Tkinter GUI paired with VPython 3D rendering.

---

## Features

### Web Studio (`web_app.py`)
- **7 Interactive 3D Shapes:** Cube, Sphere, Cylinder, Cone, upright Square Pyramid, Rectangular Prism, and solid Hemisphere dome.
- **Live Dimension Sliders:** Drag sliders (or type exact values) to resize the 3D shape in real time while recalculating volume and surface area.
- **Dark / Light Theme Toggle:** Modern glass-slate studio UI with instant theme switching.
- **Appearance Controls:** Preset color swatches, custom color picker, Shuffle button, and Opacity slider.
- **Viewport Tools:** Wireframe overlay, XYZ Axes & Grid, Auto-Rotate, camera view presets (**Iso**, **Front**, **Top**, **Side**, **Reset**), and live `Pos` / `Zoom` HUD.
- **Zero External CDN Dependencies:** Runs cleanly offline without broken scripts.
- **Strict Input Validation:** Validates finite positive numbers on both the frontend and backend (`POST /api/solve`).

### Desktop Studio (`main.py`)
- **Modern Dark Tkinter UI:** Shape selector grid, dynamic per-shape dimension labels (unused fields disabled automatically), and inline live results card.
- **VPython 3D Visualization:** Lazy-initialized interactive 3D scene centered at the origin with fixed upright pyramid orientation, visible random colors, working `Shift` speed-up, and `Spacebar` reset.

---

## Project Structure

```text
3D-Shapes-Visualization/
├── web_app.py             # Flask web server & POST /api/solve API (default port 5050)
├── templates/
│   └── index.html         # Self-contained modern 3D Web Studio UI & renderer
├── main.py                # Modern dark-themed Tkinter desktop GUI
├── solver.py              # Shared math formulas, real-world examples & validation
├── visualizer.py          # VPython 3D scene renderer & keyboard controls
├── utils.py               # Random color helper (balanced for white canvas)
├── requirements.txt       # Python package dependencies
├── .gitignore
└── README.md
```

- [web_app.py](web_app.py): Serves the browser studio at `/` and calculates shape metrics via `POST /api/solve`.
- [templates/index.html](templates/index.html): Self-contained interactive 3D renderer, lighting, camera presets, sliders, and theme toggle.
- [main.py](main.py): Desktop GUI connecting dynamic shape inputs and live results to VPython.
- [solver.py](solver.py): Single source of truth for formulas, volume, surface area, real-world examples, and input validation.
- [visualizer.py](visualizer.py): Manages the VPython 3D canvas, shape centering, and keyboard movement.
- [utils.py](utils.py): Generates visible RGB color vectors for VPython shapes.

---

## Supported Shapes & Formulas

| Shape | Inputs | Volume Formula | Surface Area Formula | Real-World Example |
| :--- | :--- | :--- | :--- | :--- |
| **Cube** | Side ($a$) | $V = a^3$ | $SA = 6a^2$ | Dice, Rubik’s Cube |
| **Sphere** | Radius ($r$) | $V = \frac{4}{3}\pi r^3$ | $SA = 4\pi r^2$ | Football, Ball |
| **Cylinder** | Radius ($r$), Height ($h$) | $V = \pi r^2 h$ | $SA = 2\pi r(h + r)$ | Water Tank, Candle |
| **Cone** | Radius ($r$), Height ($h$) | $V = \frac{1}{3}\pi r^2 h$ | $SA = \pi r\left(r + \sqrt{r^2 + h^2}\right)$ | Ice Cream Cone |
| **Square Pyramid** | Base Side ($a$), Height ($h$) | $V = \frac{1}{3}a^2 h$ | $SA = a^2 + 2a\sqrt{\left(\frac{a}{2}\right)^2 + h^2}$ | Egyptian Pyramid |
| **Rectangular Prism** | Length ($l$), Height ($h$), Width ($w$) | $V = lhw$ | $SA = 2(lh + hw + lw)$ | Bricks, Boxes |
| **Hemisphere** | Radius ($r$) | $V = \frac{2}{3}\pi r^3$ | $SA = 3\pi r^2$ | Dome |

---

## Installation & Setup

### Prerequisites
- Python **3.8+** (tested on Python 3.10)
- `pip`

### 1. Clone the repository
```bash
git clone https://github.com/Jaspreet-93/3D-Shapes-Visualization.git
cd 3D-Shapes-Visualization
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

> **Note:** `tkinter` ships with standard Python installations on Windows and macOS. On some Linux distributions, install it separately (e.g., `sudo apt install python3-tk`).

---

## Running the App

### Option A: Modern Web Studio (Recommended)
```bash
python web_app.py
```
Then open **[http://127.0.0.1:5050](http://127.0.0.1:5050)** in your browser.

To run on a custom port if `5050` is already in use:
```bash
# PowerShell (Windows)
$env:PORT=5051; python web_app.py

# macOS / Linux
PORT=5051 python web_app.py
```

### Option B: Desktop Studio (Tkinter + VPython)
```bash
python main.py
```
Select a shape, enter positive dimensions, and click **Calculate & Visualize**. The calculated results update inline in the window while VPython opens an interactive 3D canvas in your browser.

---

## Controls

### Mouse Controls (Camera)
| Action | Control |
| :--- | :--- |
| **Rotate view** | Left-click and drag |
| **Zoom in / out** | Mouse scroll wheel |
| **Pan view** | Right-click and drag (or `Shift` + drag in Web Studio) |

### Keyboard Controls (Object Movement)
*(Click the 3D canvas first; ignored while typing inside number inputs in the Web Studio.)*

| Key | Action |
| :--- | :--- |
| `A` / `D` or `←` / `→` | Move along **X** axis (left / right) |
| `R` / `F` | Move along **Y** axis (up / down) |
| `W` / `S` or `↑` / `↓` | Move along **Z** axis (forward / backward) |
| `Shift` (hold) | Faster movement |
| `Space` | Reset object to center |

---

## API Reference (`web_app.py`)

### `POST /api/solve`

**Request body:**
```json
{
  "shape": "Square Pyramid",
  "values": [4, 5]
}
```

**Success response (`200 OK`):**
```json
{
  "shape": "Square Pyramid",
  "values": [4.0, 5.0],
  "formula": "V = 1/3 a²h | SA = a² + 2al",
  "volume": 26.6667,
  "surface": 59.0813,
  "example": "Egyptian Pyramid",
  "color": "#6550b4"
}
```

Invalid shapes, missing fields, non-numeric values, or non-positive dimensions return `400 Bad Request` with `{"error": "..."}`.

---

## Note on Hemisphere Rendering
- **Web Studio** renders a true solid hemisphere dome with a flat circular base cap.
- **VPython Desktop Studio** renders a translucent sphere as a lightweight visual approximation to avoid browser round-trip blocking in VPython 7.
