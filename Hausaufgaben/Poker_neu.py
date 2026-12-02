import random

# Farbe = karte // anzahl_werte   (0 bis 3)
# Wert  = karte % anzahl_werte    (0 bis 12)


def karte_als_text(karte: int, werte: list[str], farben: list[str]) -> str:
    anzahl_werte = len(werte)
    return werte[karte % anzahl_werte] + "-" + farben[karte // anzahl_werte]


def hand_geben(karten_pro_hand: int, deck_groesse: int) -> list[int]:
    hand = []
    while len(hand) < karten_pro_hand:
        karte = random.randint(0, deck_groesse - 1)
        if karte not in hand:
            hand.append(karte)
    return hand


def hand_anzeigen(hand: list[int], werte: list[str], farben: list[str]) -> None:
    print("Hand:")
    for karte in hand:
        print(karte_als_text(karte, werte, farben))
    print("Zahlen:", hand)


def kombination_finden(hand: list[int], anzahl_werte: int) -> str:
    # zählen wie oft jeder Wert vorkommt
    anzahl = []
    for i in range(anzahl_werte):
        anzahl.append(0)
    for karte in hand:
        anzahl[karte % anzahl_werte] = anzahl[karte % anzahl_werte] + 1

    paare = 0
    drillinge = 0
    vierlinge = 0
    for a in anzahl:
        if a == 2:
            paare = paare + 1
        if a == 3:
            drillinge = drillinge + 1
        if a == 4:
            vierlinge = vierlinge + 1

    # Flush: alle Karten haben die gleiche Farbe wie die erste
    flush = True
    for karte in hand:
        if karte // anzahl_werte != hand[0] // anzahl_werte:
            flush = False

    # Straße: Werte sortieren, jeder muss 1 größer sein als der davor
    werte = []
    for karte in hand:
        werte.append(karte % anzahl_werte)
    werte.sort()

    straße = True
    for i in range(len(werte) - 1):
        if werte[i + 1] != werte[i] + 1:
            straße = False
    if werte == [0, 1, 2, 3, anzahl_werte - 1]:   # Sonderfall A-2-3-4-5
        straße = True

    # von der besten zur schlechtesten Kombination prüfen
    # Royal Flush: niedrigste Karte ist die 10 (= 5. Wert von oben)
    if straße and flush and werte[0] == anzahl_werte - 5:
        return "Royal Flush"
    elif straße and flush:
        return "Straight Flush"
    elif vierlinge == 1:
        return "Vierling"
    elif drillinge == 1 and paare == 1:
        return "Full House"
    elif flush:
        return "Flush"
    elif straße:
        return "Straße"
    elif drillinge == 1:
        return "Drilling"
    elif paare == 2:
        return "Zwei Paare"
    elif paare == 1:
        return "Paar"
    else:
        return "Hohe Karte"


def simulieren(spiele: int, namen: list[str], karten_pro_hand: int,
               deck_groesse: int, anzahl_werte: int) -> list[int]:
    zaehler = []
    for i in range(len(namen)):
        zaehler.append(0)

    for spiel in range(spiele):
        ergebnis = kombination_finden(hand_geben(karten_pro_hand, deck_groesse), anzahl_werte)
        for i in range(len(namen)):
            if namen[i] == ergebnis:
                zaehler[i] = zaehler[i] + 1

    return zaehler


def auswertung(spiele: int, namen: list[str], zaehler: list[int], richtig: list[float]) -> None:
    print()
    print("Kombination      Anzahl  Simuliert %  Richtig %  Unterschied")
    print("--------------------------------------------------------------------")

    for i in range(len(namen)):
        prozent = zaehler[i] / spiele * 100
        unterschied = prozent - richtig[i]
        # Ternary Operator mit Tuple: (wenn_False, wenn_True)[bedingung]
        richtung = ("zu wenig", "zu viel")[unterschied > 0]
        print(f"{namen[i]:<16} {zaehler[i]:>6} {prozent:>11.2f} {richtig[i]:>10.2f} {unterschied:>+8.2f} ({richtung})")


def main() -> None:
    farben = ["kreuz", "blatt", "herz", "karo"]
    werte = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "B", "D", "K", "A"]
    karten_pro_hand = 5
    deck_groesse = len(farben) * len(werte)   # 52

    namen = ["Royal Flush", "Straight Flush", "Vierling", "Full House", "Flush",
             "Straße", "Drilling", "Zwei Paare", "Paar", "Hohe Karte"]
    # richtige Werte in Prozent (Quelle: Wikipedia "Poker probability")
    richtig = [0.000154, 0.00139, 0.0240, 0.1441, 0.1965,
               0.3925, 2.1128, 4.7539, 42.2569, 50.1177]

    try:
        spiele = int(input("Wie viele Spiele sollen gespielt werden? "))
        if spiele <= 0:
            raise ValueError("Zahl muss größer als 0 sein")
    except ValueError:
        print("Ungültige Eingabe, es werden 100000 Spiele gespielt.")
        spiele = 100000

    hand = hand_geben(karten_pro_hand, deck_groesse)
    hand_anzeigen(hand, werte, farben)
    print("Kombination:", kombination_finden(hand, len(werte)))

    # Ternary Operator mit Dictionary: {True: ..., False: ...}[bedingung]
    wort = {True: "Spiel", False: "Spiele"}[spiele == 1]
    print(f"\nEs werden {spiele} {wort} gespielt ...")

    zaehler = simulieren(spiele, namen, karten_pro_hand, deck_groesse, len(werte))
    auswertung(spiele, namen, zaehler, richtig)
    print(f"\nSumme: {sum(zaehler)}")


if __name__ == "__main__":
    main()
