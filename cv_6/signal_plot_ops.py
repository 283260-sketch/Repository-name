import matplotlib.pyplot as plt


def load_signal_from_txt(path: str) -> list[float]:
    """Načte hodnoty ze souboru, kde je každé číslo na novém řádku."""
    values = []
    try:
        with open(path, 'r') as file:
            for line in file:
                line = line.strip()
                if line:  # Ignoruje prázdné řádky
                    values.append(float(line))
    except FileNotFoundError:
        print(f"Chyba: Soubor {path} nebyl nalezen.")
    except ValueError:
        print(f"Chyba: Soubor obsahuje neplatná data.")
    return values


def signal_min(values: list[float]) -> float:
    return min(values) if values else 0.0


def signal_max(values: list[float]) -> float:
    return max(values) if values else 0.0


def signal_avg(values: list[float]) -> float:
    return sum(values) / len(values) if values else 0.0


def plot_signal(values: list[float]):
    """Vykreslí čárový graf signálu."""
    plt.figure(figsize=(10, 4))
    plt.plot(values, color='red', linewidth=1)
    plt.title("EKG Signál")
    plt.xlabel("Vzorky")
    plt.ylabel("Amplituda")
    plt.grid(True)
    plt.show()


# --- TESTOVACÍ BLOK ---
if __name__ == "__main__":
    print("Spouštím testovací blok v modulu signal_plot_ops.py...")

    data = load_signal_from_txt("ekg_signal.txt")

    if data:
        print(f"Minimum: {signal_min(data)}")
        print(f"Maximum: {signal_max(data)}")
        print(f"Průměr:  {signal_avg(data)}")
        plot_signal(data)