# Restaurant-opdracht 6
# Uitverkochte gerechten staan in een set. Ze worden duidelijk gemarkeerd
# in het menu en kunnen niet worden besteld.

RESTAURANT_NAAM = "Restaurant Jens"

menu = {
    "pizza": (12.50, 20),
    "soep": (6.00, 10),
    "pasta": (11.00, 15),
    "salade": (8.50, 5),
    "ijs": (4.50, 2),
}

uitverkocht = {"soep", "ijs"}

# Lijst met regels zoals: {"gerecht": "pizza", "aantal": 2}
bestelling = []


def format_prijs(prijs):
    """Zet een prijs om naar een nette Nederlandse prijsnotatie."""
    return f"€ {prijs:.2f}".replace(".", ",")


def toon_hoofdmenu():
    print(f"\n===== {RESTAURANT_NAAM} =====")
    print("1 - toon het menu")
    print("2 - doe een bestelling")
    print("3 - toon bestelling tot nu toe")
    print("4 - rond de bestelling af")


def toon_menu():
    print("\n--- Menukaart ---")
    print(f"{'Gerecht':<20}{'Prijs':>10}{'Bereiding':>14}{'Status':>14}")
    print("-" * 58)

    for gerecht, (prijs, minuten) in menu.items():
        status = "UITVERKOCHT" if gerecht in uitverkocht else ""
        print(f"{gerecht.title():<20}{format_prijs(prijs):>10}"
              f"{f'{minuten} min':>14}{status:>14}")

    print("\nGerechten met 'UITVERKOCHT' kunnen niet worden besteld.")


def vraag_aantal(gerecht):
    """Vraag net zolang om een aantal totdat de invoer geldig is."""
    while True:
        invoer = input(f"Hoeveel porties van {gerecht.title()} wilt u?\n> ").strip()

        try:
            aantal = int(invoer)
        except ValueError:
            print("Ongeldige invoer. Typ een heel getal groter dan 0.")
            continue

        if aantal <= 0:
            print("Het aantal moet groter zijn dan 0.")
            continue

        return aantal


def voeg_toe_aan_bestelling(gerecht, aantal):
    """Voeg een gerecht toe of tel het aantal op bij een bestaande regel."""
    for regel in bestelling:
        if regel["gerecht"] == gerecht:
            regel["aantal"] += aantal
            return

    bestelling.append({"gerecht": gerecht, "aantal": aantal})


def doe_bestelling():
    gerecht = input("Wat wilt u bestellen?\n> ").strip().lower()

    if gerecht == "":
        print("U heeft niets ingevuld. Probeer het opnieuw.")
    elif gerecht not in menu:
        print(f"Sorry, '{gerecht}' staat niet op het menu.")
    elif gerecht in uitverkocht:
        print(f"Let op: {gerecht.title()} is uitverkocht. Kies een ander gerecht.")
    else:
        prijs, minuten = menu[gerecht]
        aantal = vraag_aantal(gerecht)
        voeg_toe_aan_bestelling(gerecht, aantal)
        print(f"Uw bestelling is bevestigd: {aantal}x {gerecht.title()} voor "
              f"{format_prijs(prijs * aantal)}.")
        print(f"De bereidingstijd is ongeveer {minuten} minuten per portie.")


def toon_bestelling():
    print("\n--- Uw bestelling tot nu toe ---")

    if not bestelling:
        print("U heeft nog niets besteld.")
    else:
        for regel in bestelling:
            gerecht = regel["gerecht"]
            aantal = regel["aantal"]
            prijs, minuten = menu[gerecht]
            print(f"{aantal}x {gerecht.title():<18}{format_prijs(prijs * aantal):>10}")

    totaal = sum(menu[regel["gerecht"]][0] * regel["aantal"] for regel in bestelling)
    print("-" * 40)
    print(f"{'Totaal':<20}{format_prijs(totaal):>10}")


def main():
    print(f"Welkom bij {RESTAURANT_NAAM}!")

    while True:
        toon_hoofdmenu()
        keuze = input("Maak een keuze (1, 2, 3 of 4):\n> ").strip()

        if keuze == "1":
            toon_menu()
        elif keuze == "2":
            doe_bestelling()
        elif keuze == "3":
            toon_bestelling()
        elif keuze == "4":
            toon_bestelling()
            print(f"\nBedankt voor uw bezoek aan {RESTAURANT_NAAM}. Tot ziens!")
            break
        else:
            print("Ongeldige invoer. Kies 1, 2, 3 of 4.")


if __name__ == "__main__":
    main()
