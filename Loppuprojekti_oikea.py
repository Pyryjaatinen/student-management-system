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








# Opiskelijoiden lataaminen/lukeminen tiedostosta

def lue_opiskelijat_tiedostosta():
    lista = []
    try:                                                               
        with open("opiskelijat.txt", "r", encoding="utf-8") as t:   #avataan lukutilassa.
            for rivi in t:
                try:
                    lista.append(eval(rivi.strip()))      #eval muuttaa tekstisanakirjan oikeaksi sanakirjaksi ja opiskelija lisätään listaan.
                except:     
                    pass        #jos virheellinen rivi se ohitetaan.
    except:                 
        pass
    return lista            #jos tiedostoa ei ole olemasssa tai ei voida lukea palautetaan tyhjä lista.


#näytä kaikki opsikelijat

def näytä_kaikki_opiskelijat():
    opiskelijat = lue_opiskelijat_tiedostosta()     

    if len(opiskelijat) == 0:               # pituus check, jos pituus nolla on lista tyhjä eli "ei opiskelijoita".
        print("Ei opiskelijoita.")
    else:
        print("Opiskelijat:")               # muuten tulostetaan opiskelijat kuin ne ovat
        for o in opiskelijat:
            print(o)


#opiskelijan hakeminen 

def hae_opiskelija():
    hakusana = input("Anna nimi tai opiskelijanumero: ")         #input joko nimi tai ID.
    opiskelijat = lue_opiskelijat_tiedostosta()

    for o in opiskelijat:               #Jokainien listan opiskelija käydään läpi ja tarkasstetaan täsmääkö input nimeen tai ID:n
        if o.get("opiskelijanumero") == hakusana or o.get("nimi") == hakusana:  
            print("Löytyi opiskelija:")
            print(o)                    #jos opiskelija löytyy tulostuu se ja jos annettu haku ei täsmää mi kumpaankaan tulostuu "ei löytynyt"
            return

    print("Ei löytynyt.")


#Opiskelijan arvosanan muokkaaminen/päivitys

def päivitä_arvosana():                             
    numero = input("Anna opiskelijanumero: ")               
    opiskelijat = lue_opiskelijat_tiedostosta()

    löytyi = False          #asetetaam löytyi muuttuja = false. kun alempi loop on käyty läpi eikä opiskelijaa löydy, "löytyi = false" mihin verrataan.

    for o in opiskelijat:                           # jos opiskelija löytyy ID:llä kysytyään kurssi ja arvosana 
        if o.get("opiskelijanumero") == numero:
            kurssi = input("Anna kurssi: ")
            arvosana = input("Anna arvosana: ")

            if "arvosanat" not in o:                #jos arvosanaa ei ole vielä, tämä tekee sille sanakirjan.
                o["arvosanat"] = {}

            o["arvosanat"][kurssi] = arvosana       # tässä arvosana ja kurssi tallennetaan
            print("Arvosana lisätty/päivitetty.")
            loytyi = True                           # ja jos loopissa tämä tapahtuu tulee break
            break               

    if not löytyi:                                   # jos löytyä pysyy falsena if ehto tapahtuu ja tulostuu "opiskelijaa ei löytynyt"
        print("Opiskelijaa ei löytynyt.")
        return

                                                    # tallennetaan päivitetty lista takaisin
    with open("opiskelijat.txt", "w", encoding="utf-8") as t:       
        for o in opiskelijat:
            t.write(str(o) + "\n")

#
#opiskelijan poisto

def poista_opiskelija():
    numero = input("Anna poistettavan opiskelijanumero: ")
    opiskelijat = lue_opiskelijat_tiedostosta()

    uusi_lista = []             # uusi lista on lista, johon tulee ne mitkä jäävät jäljelle 
    poistettu = False           

    for o in opiskelijat:       #käydään opiskelijat läpi
        if o.get("opiskelijanumero") == numero:       #jos opsiskelijanumero täsmää sitä ei lisätä uuteen listaan
            poistettu = True        #tällä merkitään että poistaminen onnistui
        else:
            uusi_lista.append(o)        #muut opiskelijat säilytetään

    if not poistettu:
        print("Opiskelijaa ei löytynyt.")   
        return              #jos opiskelijaa ei löytynyt ollenkaan palataan päävalikkoon return

    with open("opiskelijat.txt", "w", encoding="utf-8") as t:       #lopuksi kirjoitetaan uusi lista tiedostoon
        for o in uusi_lista:
            t.write(str(o) + "\n")

    print("Opiskelija poistettu.")


#päävalikko / Main

def main():                 #päävalikko on pysyy päällä kunnes käyttäjä valitsee lopeta.
    while True:
        print("\n=== Student Management System ===")
        print("1. Lisää opiskelija")
        print("2. Näytä kaikki")
        print("3. Hae opiskelija")
        print("4. Päivitä arvosana")
        print("5. Poista opiskelija")
        print("6. Lopeta")

        valinta = input("Valinta: ")    #käyttäjä valitsee valikosta numerolla haluamansa komennon

        if valinta == "1":
            opiskelija = kerää_opiskelija_tiedot()
            print("Tallennetaan...")
            tallenna_tiedot_tiedostoon(opiskelija)
            print("Tallennettu.")

        elif valinta == "2":
            näytä_kaikki_opiskelijat()

        elif valinta == "3":
            hae_opiskelija()

        elif valinta == "4":
            päivitä_arvosana()

        elif valinta == "5":
            poista_opiskelija()

        elif valinta == "6":
            print("Lopeta")
            break

        else:
            print("virheellinen valinta.")


if __name__ == "__main__":
    main()
