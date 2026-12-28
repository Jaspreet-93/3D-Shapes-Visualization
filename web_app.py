from flask import Flask, jsonify, render_template, request
import random
from solver import calculate

app = Flask(__name__)

SHAPE_META = {
    "Cube": [
        {"name": "Side (a)", "placeholder": "e.g. 4", "default": 4},
    ],
    "Sphere": [
        {"name": "Radius (r)", "placeholder": "e.g. 3", "default": 3},
    ],
    "Cylinder": [
        {"name": "Radius (r)", "placeholder": "e.g. 2.5", "default": 2.5},
        {"name": "Height (h)", "placeholder": "e.g. 5", "default": 5},
    ],
    "Cone": [
        {"name": "Radius (r)", "placeholder": "e.g. 3", "default": 3},
        {"name": "Height (h)", "placeholder": "e.g. 5", "default": 5},
    ],
    "Square Pyramid": [
        {"name": "Base Side (a)", "placeholder": "e.g. 4", "default": 4},
        {"name": "Height (h)", "placeholder": "e.g. 5", "default": 5},
    ],
    "Rectangular Prism": [
        {"name": "Length (l)", "placeholder": "e.g. 5", "default": 5},
        {"name": "Height (h)", "placeholder": "e.g. 3", "default": 3},
        {"name": "Width / Breadth (w)", "placeholder": "e.g. 4", "default": 4},
    ],
    "Hemisphere": [
        {"name": "Radius (r)", "placeholder": "e.g. 3", "default": 3},
    ],
}


def _random_hex_color():
    r = random.randint(45, 205)
    g = random.randint(45, 205)
    b = random.randint(45, 205)
    return f"#{r:02x}{g:02x}{b:02x}"


@app.route("/")
def index():
    return render_template("index.html", shape_meta=SHAPE_META)


@app.route("/api/solve", methods=["POST"])
def api_solve():
    data = request.get_json(silent=True) or {}
    shape = data.get("shape")
    raw_values = data.get("values")

    if shape not in SHAPE_META:
        return jsonify({"error": f"Unsupported shape: {shape}"}), 400

    fields = SHAPE_META[shape]
    if not isinstance(raw_values, list) or len(raw_values) < len(fields):
        return jsonify({"error": f"Please enter all {len(fields)} dimension(s) for {shape}."}), 400

    parsed = []
    for idx, field in enumerate(fields):
        val = raw_values[idx]
        if val is None or str(val).strip() == "":
            return jsonify({"error": f"Please enter a value for {field['name']}."}), 400
        try:
            num = float(val)
        except (TypeError, ValueError):
            return jsonify({"error": f"Please enter a valid number for {field['name']}."}), 400
        parsed.append(num)

    try:
        result = calculate(shape, *parsed)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400

    if not result:
        return jsonify({"error": f"Unsupported shape: {shape}"}), 400

    return jsonify(
        {
            "shape": shape,
            "values": parsed,
            "formula": result["formula"],
            "volume": round(result["volume"], 4),
            "surface": round(result["surface"], 4),
            "example": result["example"],
            "color": _random_hex_color(),
        }
    )


if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5050))
    app.run(host="127.0.0.1", port=port, debug=False)
