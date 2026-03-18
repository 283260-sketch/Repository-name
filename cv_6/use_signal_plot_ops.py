import signal_plot_ops as spo


def main():
    path = "ekg_signal.txt"

    # Načtení dat
    signal = spo.load_signal_from_txt(path)

    if signal:
        # Výpočet průměru
        avg_val = spo.signal_avg(signal)
        print(f"Průměrná hodnota signálu v externím skriptu: {avg_val:.4f}")

        # Vykreslení
        spo.plot_signal(signal)


if __name__ == "__main__":
    main()