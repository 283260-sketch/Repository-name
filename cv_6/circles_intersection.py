from circles_stats import has_intersection
from circles_intersection_draw import draw_data

def main():
    # Definice testovacích dat
    circle_1 = {"x": 0, "y": 0, "r": 2}
    circle_2 = {"x": 3, "y": 0, "r": 2}

    # Výpočet
    result = has_intersection(circle_1, circle_2)

    # Textový výstup do terminálu
    if result["intersects"]:
        count = result["intersections_count"]
        msg = f"Kružnice se protínají a mají {count} průnik(y/ů)."
        if count == float('inf'):
            msg = "Kružnice jsou identické a mají nekonečno průniků."
    else:
        msg = "Kružnice se neprotínají."

    print("-" * 30)
    print(msg)
    print(f"Slovník výsledků: {result}")
    print("-" * 30)

    # Vykreslení
    draw_data(circle_1, circle_2)

if __name__ == "__main__":
    main()