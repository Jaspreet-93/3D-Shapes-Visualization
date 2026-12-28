# visualizer.py
from vpython import canvas, box, sphere, cylinder, cone, pyramid, vector, color
from utils import random_color

# Lazy-initialized interactive 3D canvas
scene = None

# Keeps track of the current shape and its centered reset position
current_object = None
default_pos = vector(0, 0, 0)


def _get_scene():
    """Create the VPython canvas on first use."""
    global scene
    if scene is None:
        scene = canvas(
            title="3D Shapes Explorer (Move the Shape with Keyboard)",
            width=900,
            height=600,
            center=vector(0, 0, 0),
            background=color.white,
        )
        scene.userspin = True   # left-drag: rotate camera
        scene.userzoom = True   # scroll: zoom camera
        scene.userpan = True    # right-drag: pan camera
        scene.forward = vector(-1, -1, -1)
        scene.bind("keydown", _on_keydown)
    return scene


def _clear_scene():
    """Remove previous objects from the scene."""
    global current_object
    active_scene = _get_scene()
    for obj in list(active_scene.objects):
        obj.visible = False
    current_object = None


def _object_scale():
    """Pick a good move step based on the size of the current object."""
    if current_object is None:
        return 0.1
    try:
        if hasattr(current_object, "radius") and current_object.radius > 0:
            s = current_object.radius
        elif hasattr(current_object, "size"):
            s = max(current_object.size.x, current_object.size.y, current_object.size.z)
        elif hasattr(current_object, "axis"):
            ax = current_object.axis
            s = (ax.x**2 + ax.y**2 + ax.z**2) ** 0.5
        else:
            s = 1.0
    except Exception:
        s = 1.0
    # 5% of the object’s big dimension, with a small minimum
    return max(0.02, 0.05 * s)


def _on_keydown(evt):
    """Keyboard handler: move the actual object in 3D space."""
    if current_object is None:
        return

    # Base step scales with object size
    step = _object_scale()

    # VPython 7 exposes evt.shift as a boolean (no evt.modifiers)
    if getattr(evt, "shift", False):
        step *= 4

    k = evt.key.lower()

    # Move along axes:
    # X: left/right, Y: up/down, Z: forward/back
    if k in ("a", "left", "arrowleft"):
        current_object.pos.x -= step
    elif k in ("d", "right", "arrowright"):
        current_object.pos.x += step
    elif k == "r":                      # up
        current_object.pos.y += step
    elif k == "f":                      # down
        current_object.pos.y -= step
    elif k in ("w", "up", "arrowup"):   # forward (towards camera by convention)
        current_object.pos.z += step
    elif k in ("s", "down", "arrowdown"):  # backward (away)
        current_object.pos.z -= step
    elif k in (" ", "space"):
        current_object.pos = vector(default_pos)  # reset to centered position


def visualize(shape, val1=0.0, val2=0.0, val3=0.0):
    """
    Draw the requested shape in 3D (click canvas to focus, then use keys):
      - A / D or Left / Right : move left/right (X)
      - R / F                 : move up/down (Y)
      - W / S or Up / Down    : move forward/back (Z)
      - Shift                 : faster movement
      - Space                 : reset to center
    """
    global current_object, default_pos
    active_scene = _get_scene()
    _clear_scene()
    c = random_color()
    default_pos = vector(0, 0, 0)

    if shape == "Cube":
        s = float(val1)
        current_object = box(canvas=active_scene, size=vector(s, s, s), color=c)

    elif shape == "Sphere":
        r = float(val1)
        current_object = sphere(canvas=active_scene, radius=r, color=c)

    elif shape == "Cylinder":
        r, h = float(val1), float(val2)
        default_pos = vector(0, -h / 2, 0)
        current_object = cylinder(
            canvas=active_scene, pos=vector(default_pos), axis=vector(0, h, 0), radius=r, color=c
        )

    elif shape == "Cone":
        r, h = float(val1), float(val2)
        default_pos = vector(0, -h / 2, 0)
        current_object = cone(
            canvas=active_scene, pos=vector(default_pos), axis=vector(0, h, 0), radius=r, color=c
        )

    elif shape == "Square Pyramid":
        a, h = float(val1), float(val2)
        default_pos = vector(0, -h / 2, 0)
        current_object = pyramid(
            canvas=active_scene,
            pos=vector(default_pos),
            axis=vector(0, h, 0),
            up=vector(0, 0, -1),
            size=vector(h, a, a),
            color=c,
        )

    elif shape == "Rectangular Prism":
        l, h, w = float(val1), float(val2), float(val3)
        current_object = box(canvas=active_scene, size=vector(l, h, w), color=c)

    elif shape == "Hemisphere":
        r = float(val1)
        # Simple visual: translucent sphere (hemisphere mesh requires browser round-trip)
        current_object = sphere(canvas=active_scene, radius=r, color=c, opacity=0.7)

    else:
        raise ValueError(f"Unsupported shape: {shape}")

    # Nice initial view
    active_scene.center = vector(0, 0, 0)
    active_scene.autoscale = True
