from vpython import vector
import random

# Generate random color visible against a white background
def random_color():
    return vector(
        random.uniform(0.1, 0.85),
        random.uniform(0.1, 0.85),
        random.uniform(0.1, 0.85),
    )
