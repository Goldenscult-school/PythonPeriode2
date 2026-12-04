# Restaurant-opdracht 1
# Een eenvoudig bestelprogramma met een dictionary als menukaart.

RESTAURANT_NAAM = "Restaurant Jens"

menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50,
}


def format_prijs(prijs):
    """Zet een prijs om naar een nette Nederlandse prijsnotatie."""
    return f"€ {prijs:.2f}".replace(".", ",")


def toon_hoofdmenu():
    print(f"\n===== {RESTAURANT_NAAM} =====")
    print("1 - toon het menu")
    print("2 - doe een bestelling")
    print("3 - rond de bestelling af")


def toon_menu():
    print("\n--- Menukaart ---")
    print(f"{'Gerecht':<20}{'Prijs':>10}")
    print("-" * 30)

    for gerecht, prijs in menu.items():
        print(f"{gerecht.title():<20}{format_prijs(prijs):>10}")


def doe_bestelling():
    gerecht = input("Wat wilt u bestellen?\n> ").strip().lower()

    if gerecht == "":
        print("U heeft niets ingevuld. Probeer het opnieuw.")
    elif gerecht in menu:
        prijs = menu[gerecht]
        print(f"{gerecht.title()} wordt besteld voor {format_prijs(prijs)}.")
    else:
        print(f"Sorry, '{gerecht}' staat niet op het menu.")


def main():
    print(f"Welkom bij {RESTAURANT_NAAM}!")

    while True:
        toon_hoofdmenu()
        keuze = input("Maak een keuze (1, 2 of 3):\n> ").strip()

        if keuze == "1":
            toon_menu()
        elif keuze == "2":
            doe_bestelling()
        elif keuze == "3":
            print(f"\nBedankt voor uw bezoek aan {RESTAURANT_NAAM}. Tot ziens!")
            break
        else:
            print("Ongeldige invoer. Kies 1, 2 of 3.")


if __name__ == "__main__":
    main()
