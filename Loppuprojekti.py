def kerää_opiskelija_tiedot():
    opiskelija = {}

    opiskelija["opiskelijanumero"] = input("Anna opiskelijanumero: ")
    opiskelija["nimi"] = input("Anna nimi: ")
    opiskelija["ikä"] = input("Anna ikä: ")

    kurssit_syöte = input("Anna kurssit (pilkuilla eroteltuna): ")
    opiskelija["kurssit"] = [kurssi.strip() for kurssi in kurssit_syöte.split(",")]

    return opiskelija


def tallenna_tiedot_tiedostoon(opiskelija, tiedostonimi="opiskelijat.txt"):
    with open(tiedostonimi, "a", encoding="utf-8") as tiedosto:
        tiedosto.write(f"{opiskelija}\n")


def main():
    opiskelija = kerää_opiskelija_tiedot()
    print("\nTallennetaan tiedot...")
    tallenna_tiedot_tiedostoon(opiskelija)
    print("Tiedot tallennettu!")


if __name__ == "__main__":
    main()