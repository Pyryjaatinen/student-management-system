





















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
