ausgaben = []

print("=== Einfacher Ausgaben-Tracker ===")

while True:
    print("\n1 - Ausgabe hinzufügen")
    print("2 - Ausgaben und Summe anzeigen")
    print("3 - Beenden")

    auswahl = input("Wähle eine Option (1/2/3): ").strip()

    if auswahl == "1":
        beschreibung = input("Was hast du gekauft? ").strip()
        betrag_text = input("Wie viel hat es gekostet? (z. B. 12.50): ").strip().replace(",", ".")

        try:
            betrag = float(betrag_text)
            if betrag <= 0:
                print("Bitte einen Betrag größer als 0 eingeben.")
                continue
            ausgaben.append((beschreibung, betrag))
            print(f"'{beschreibung}' ({betrag:.2f} EUR) wurde gespeichert!")
        except ValueError:
            print("Ungültiger Betrag. Bitte nur Zahlen eingeben.")

    elif auswahl == "2":
        if not ausgaben:
            print("Noch keine Ausgaben eingetragen.")
        else:
            print("\n--- Deine Ausgaben ---")
            summe = 0.0
            for nr, (beschreibung, betrag) in enumerate(ausgaben, start=1):
                print(f"{nr}. {beschreibung} - {betrag:.2f} EUR")
                summe += betrag
            print("-" * 28)
            print(f"Gesamtsumme: {summe:.2f} EUR")

    elif auswahl == "3":
        print("Bis zum nächsten Mal! Viel Erfolg beim Lernen.")
        break

    else:
        print("Ungültige Auswahl. Bitte 1, 2 oder 3 eingeben.")