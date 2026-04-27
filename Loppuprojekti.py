def kerää_opiskelija_tiedot():
    # luo funktion joka kerää opiskelijan tiedot

    opiskelija = {}
# luo tyhjän sanakirjan
    opiskelija["opiskelijanumero"] = input("Anna opiskelijanumero: ")
    opiskelija["nimi"] = input("Anna nimi: ")
    opiskelija["ikä"] = input("Anna ikä: ")
#pyytää käyttäjältä opiskelijan tiedot ja tallentaa ne sanakirjaan
    kurssit_syöte = input("Anna kurssit (pilkuilla eroteltuna): ")
  

    opiskelija["kurssit"] = [kurssi.strip() for kurssi in kurssit_syöte.split(",")]
# jakaa tekstin pilkun kohdalta sekä poistaa ylmääräiset välilyönnit. ja tallentaa kurssitq sanakirjaan listana
    return opiskelija
#palauttaa kerätyt tiedot sanakirjana

def tallenna_tiedot_tiedostoon(opiskelija, tiedostonimi="opiskelijat.txt"):
    #luo funktion joka tallentaa opiskelijan tiedot tekstitiedostoon
    with open(tiedostonimi, "a", encoding="utf-8") as tiedosto:
        #avaa tiedoston, lisää  ja valmistaa ääkkösten toiminnan
        tiedosto.write(f"{opiskelija}\n")
#kirjoittaa sanakirjan tekstimuodossa tiedostoon ja lisää rivinvaihdon

def main():
    opiskelija = kerää_opiskelija_tiedot()
    #kutsuu tiedonkeruu funktiota ja palauttaa sanakirjan.
    print("\nTallennetaan tiedot...")
    tallenna_tiedot_tiedostoon(opiskelija)
    print("Tiedot tallennettu!")
#tallentaa kerätyt tiedot tiedostoon ja ilmoittaa käyttäjälle onnistuneesta tallennuksesta

if __name__ == "__main__":
    main()
    #varmistaa että main funktio ajetaan vain jos skripti suoritetaan suoraan, eikä tuotaessa moduulina.