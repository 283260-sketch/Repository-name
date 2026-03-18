import math

def radius_sum(r1, r2):
    """Vrátí součet poloměrů."""
    return r1 + r2

def euclid_distance(x1, y1, x2, y2):
    """Vrátí vzdálenost mezi dvěma body [x1, y1] a [x2, y2]."""
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

def has_intersection(circle_1, circle_2):
    """ Rozhodne o průniku a vrátí slovník s výsledky.
    Zohledňuje i vnitřní polohu kružnic (Bonus 3.7).
    """
    d = euclid_distance(circle_1["x"], circle_1["y"], circle_2["x"], circle_2["y"])
    r_sum = radius_sum(circle_1["r"], circle_2["r"])
    r_diff = abs(circle_1["r"] - circle_2["r"])

    # Případ: Kružnice jsou identické
    if math.isclose(d, 0) and math.isclose(circle_1["r"], circle_2["r"]):
        return {"intersects": True, "intersections_count": float('inf'), "note": "Kružnice splývají"}

    # Vnější dotyk nebo dva průniky
    if d < r_sum and d > r_diff:
        return {"intersects": True, "intersections_count": 2}
    elif math.isclose(d, r_sum) or math.isclose(d, r_diff):
        return {"intersects": True, "intersections_count": 1}
    else:
        return {"intersects": False, "intersections_count": 0}