# Restaurant-opdracht 4
# Extra menu-optie: de bestelling tot nu toe bekijken.

RESTAURANT_NAAM = "Restaurant Jens"

menu = {
    "pizza": (12.50, 20),
    "soep": (6.00, 10),
    "pasta": (11.00, 15),
    "salade": (8.50, 5),
    "ijs": (4.50, 2),
}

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
    print(f"{'Gerecht':<20}{'Prijs':>10}{'Bereiding':>14}")
    print("-" * 44)

    for gerecht, (prijs, minuten) in menu.items():
        print(f"{gerecht.title():<20}{format_prijs(prijs):>10}{f'{minuten} min':>14}")


def doe_bestelling():
    gerecht = input("Wat wilt u bestellen?\n> ").strip().lower()

    if gerecht == "":
        print("U heeft niets ingevuld. Probeer het opnieuw.")
    elif gerecht in menu:
        prijs, minuten = menu[gerecht]
        bestelling.append(gerecht)
        print(f"{gerecht.title()} wordt besteld voor {format_prijs(prijs)}.")
        print(f"De bereidingstijd is ongeveer {minuten} minuten.")
    else:
        print(f"Sorry, '{gerecht}' staat niet op het menu.")


def toon_bestelling():
    print("\n--- Uw bestelling tot nu toe ---")

    if not bestelling:
        print("U heeft nog niets besteld.")
    else:
        for nummer, gerecht in enumerate(bestelling, start=1):
            prijs, minuten = menu[gerecht]
            print(f"{nummer}. {gerecht.title():<20}{format_prijs(prijs):>10}")

    totaal = sum(menu[gerecht][0] for gerecht in bestelling)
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
