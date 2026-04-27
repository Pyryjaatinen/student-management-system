# tänne laitetaan kaikki opiskelijat ohjelman ajaksi
opiskelijat = {}

def lisää_opiskelija():
    # kysytään opiskelijan tiedot
    opid = input("Anna opiskelijanumero: ")
    nimi = input("Anna opiskelijan nimi: ")
    ikä = input("Anna opiskelijan ikä: ")

    # kurssit annetaan pilkuilla, niin pilkotaan ne listaksi
    kurssit = input("Anna kurssit (pilkuilla eroteltuna): ").split(",")
    kurssit = [k.strip() for k in kurssit]  # otetaan turhat välilyönnit pois

    # tallennetaan opiskelijan tiedot sanakirjaan
    opiskelijat[opid] = {
        "nimi": nimi,
        "ikä": ikä,
        "kurssit": kurssit,
        "arvosanat": {}  # arvosanat lisätään myöhemmin
    }

    print("Opiskelija lisätty!\n")


def näytä_opiskelijat():
    # pyydetän tulostamaan opiskelijat ja heidän tiedot
    if not opiskelijat:
        print("Ei opiskelijoita.\n")
        return
# ei ole tallennettuja opiskelijoita 

    # käydään kaikki opiskelijat läpi ja tulostetaan tiedot
    for opid, t in opiskelijat.items():
        print(f"ID: {opid}")
        print(f"  Nimi: {t['nimi']}")
        print(f"  Ikä: {t['ikä']}")
        print(f"  Kurssit: {t['kurssit']}")
        print(f"  Arvosanat: {t['arvosanat']}\n")


def lisää_arvosana():
    # kysytään kenelle lisätään arvosana
    opid = input("Anna opiskelijanumero: ")

    # lisätään arvosana
    if opid not in opiskelijat:
        print("Opiskelijaa ei löytynyt.\n")
        return
                 #kyseisellä opiskelija numerolla ei löytynyt opiskelijaa
    # kysytään kurssi ja arvosana
    kurssi = input("Kurssi: ")
    arvosana = input("Arvosana: ")

    # lisätään arvosana opiskelijan tietoihin
    opiskelijat[opid]["arvosanat"][kurssi] = arvosana
    print("Arvosana lisätty!\n")


def hae_opiskelija():
    # käyttäjä voi hakea opiskelijoita opiskelija ID llä tai nimellä
    hakusana = input("Anna ID tai nimi: ")

    # tarkistetaan löytyykö ID:llä
    if hakusana in opiskelijat:
        print(opiskelijat[hakusana], "\n")
        return

    # jos ei löytynyt, etsitään nimellä
    for opid, t in opiskelijat.items():
        if t["nimi"].lower() == hakusana.lower():
            print(t, "\n")
            return

    # jos ei löydy kummallakaan tavalla
    print("Opiskelijaa ei löytynyt.\n")


def poista_opiskelija():
    # kysytään kenet poistetaan
    oid = input("Anna poistettava ID: ")

    # poistetaan jos löytyy
    if oid in opiskelijat:
        del opiskelijat[oid]
        print("Opiskelija poistettu!\n")
    else:
        print("Opiskelijaa ei löytynyt.\n")


def tallenna_tiedostoon():
    # tallennetaan kaikki opiskelijat txt-tiedostoon
    with open("opiskelijat.txt", "w", encoding="utf-8") as f:
        # kirjoitetaan jokainen opiskelija omalle rivilleen
        for oid, t in opiskelijat.items():
            f.write(f"{oid} | {t['nimi']} | {t['ikä']} | {t['kurssit']} | {t['arvosanat']}\n")

    print("Tiedot tallennettu tiedostoon!\n")


def main():
    # ohjelman päävalikko, pyörii niin kauan kunnes lopetetaan
    while True:
        print("1. Lisää opiskelija")
        print("2. Näytä opiskelijat")
        print("3. Lisää arvosana")
        print("4. Hae opiskelijaa")
        print("5. Poista opiskelija")
        print("6. Tallenna tiedot txt-tiedostoon")
        print("7. Lopeta")

        # käyttäjä valitsee toiminnon
        v = input("Valinta: ")

        if v == "1":
            lisää_opiskelija()
        elif v == "2":
            näytä_opiskelijat()
        elif v == "3":
            lisää_arvosana()
        elif v == "4":
            hae_opiskelija()
        elif v == "5":
            poista_opiskelija()
        elif v == "6":
            tallenna_tiedostoon()
        elif v == "7":
            print("Ohjelma suljetaan.")
            break
        else:
            # jos valinta ei ole 1–7
            print("Virheellinen valinta.\n")



if __name__ == "__main__":
    main()
