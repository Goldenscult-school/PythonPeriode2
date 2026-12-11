

aanmeldingen = set()
playlist = []  # tuples van de vorm (artiest, titel)
status = {}    # naam -> (betaald, aanwezig)


def normaliseer_naam(naam):
    return " ".join(naam.strip().split()).title()


def toon_menu():
    print("\n===== SCHOOLFEEST =====")
    print("1 - registreer aanmeldingen")
    print("2 - bekijk aanmeldingen")
    print("3 - voeg je favoriete muzieknummer toe aan de playlist")
    print("4 - bekijk playlist")
    print("5 - verwerk betaling")
    print("6 - verwerk aanwezigheid")
    print("7 - bekijk status")
    print("8 - einde programma")


def registreer_aanmeldingen():
    invoer = input("Geef de namen op, gescheiden door komma's:\n> ")

    namen = [normaliseer_naam(deel) for deel in invoer.split(",")]
    namen = [naam for naam in namen if naam != ""]

    if not namen:
        print("Je hebt geen namen ingevuld.")
        return

    for naam in namen:
        if naam in aanmeldingen:
            print(f"{naam} was al aangemeld en is niet nog een keer toegevoegd.")
        else:
            aanmeldingen.add(naam)
            status[naam] = (False, False)
            print(f"{naam} is aangemeld.")


def bekijk_aanmeldingen():
    print("\n--- Aanmeldingen ---")

    if not aanmeldingen:
        print("Er zijn nog geen aanmeldingen.")
        return

    for naam in sorted(aanmeldingen):
        print(naam)


def voeg_nummer_toe():
    titel = input("Wat is de titel van het nummer?\n> ").strip()
    artiest = input("Wat is de artiest?\n> ").strip()

    if titel == "" or artiest == "":
        print("Titel en artiest mogen niet leeg zijn.")
        return

    playlist.append((artiest, titel))
    print(f"'{titel}' van {artiest} is toegevoegd aan de playlist.")


def bekijk_playlist():
    print("\n--- Playlist ---")

    if not playlist:
        print("De playlist is nog leeg.")
        return

    for nummer, (artiest, titel) in enumerate(playlist, start=1):
        print(f"{nummer}. {artiest} - {titel}")


def verwerk_betaling():
    naam = normaliseer_naam(input("Voor welke persoon is er betaald?\n> "))

    if naam not in aanmeldingen:
        print(f"{naam} is niet aangemeld, dus er kan niet worden betaald.")
        return

    betaald, aanwezig = status[naam]

    if betaald:
        print(f"{naam} heeft al betaald.")
        return

    status[naam] = (True, aanwezig)
    print(f"De betaling voor {naam} is verwerkt.")


def verwerk_aanwezigheid():
    naam = normaliseer_naam(input("Welke persoon is aangekomen op het feest?\n> "))
    
    if naam not in aanmeldingen:
        print(f"{naam} is niet aangemeld, dus kan niet als aanwezig worden gezet.")
        return

    betaald, aanwezig = status[naam]

    if aanwezig:
        print(f"{naam} is al als aanwezig geregistreerd.")
        return

    status[naam] = (betaald, True)
    print(f"{naam} is als aanwezig geregistreerd.")


def bekijk_status():
    naam = normaliseer_naam(input("Voor welke naam wil je de status zien?\n> "))

    if naam not in aanmeldingen:
        print(f"{naam} is niet aangemeld.")
        return

    betaald, aanwezig = status[naam]
    print(f"\n--- Status van {naam} ---")
    print("Aangemeld: ja")
    print(f"Betaald:   {'ja' if betaald else 'nee'}")
    print(f"Aanwezig:  {'ja' if aanwezig else 'nee'}")



print("Welkom bij het schoolfeest!")

while True:
    toon_menu()
    keuze = input("Kies je optie: ").strip()

    match keuze:
        case "1":
            registreer_aanmeldingen()
        case "2":
            bekijk_aanmeldingen()
        case "3":
            voeg_nummer_toe()
        case "4":
            bekijk_playlist()
        case "5":
            verwerk_betaling()
        case "6":
            verwerk_aanwezigheid()
        case "7":
            bekijk_status()
        case "8":
            print("Einde programma. Tot op het schoolfeest!")
            break
        case _:
            print("Ongeldige input. Kies een nummer van 1 tot en met 8.")


