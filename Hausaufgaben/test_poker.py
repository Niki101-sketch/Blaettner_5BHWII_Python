from Poker_neu import karte_als_text, hand_geben, kombination_finden

FARBEN = ["kreuz", "blatt", "herz", "karo"]
WERTE = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "B", "D", "K", "A"]


# ---------- karte_als_text ----------

def test_erste_karte():
    assert karte_als_text(0, WERTE, FARBEN) == "2-kreuz"


def test_letzte_karte():
    assert karte_als_text(51, WERTE, FARBEN) == "A-karo"


def test_herz_ass():
    assert karte_als_text(38, WERTE, FARBEN) == "A-herz"


# ---------- hand_geben ----------

def test_hand_hat_5_karten():
    assert len(hand_geben(5, 52)) == 5


def test_hand_keine_doppelten():
    for i in range(1000):
        hand = hand_geben(5, 52)
        assert len(set(hand)) == 5


def test_hand_karten_zwischen_0_und_51():
    for i in range(1000):
        for karte in hand_geben(5, 52):
            assert 0 <= karte <= 51


# ---------- kombination_finden ----------

def test_royal_flush():
    # 10, B, D, K, A in kreuz
    assert kombination_finden([8, 9, 10, 11, 12], 13) == "Royal Flush"


def test_straight_flush():
    # 2, 3, 4, 5, 6 in herz
    assert kombination_finden([26, 27, 28, 29, 30], 13) == "Straight Flush"


def test_vierling():
    # vier Könige + eine 2
    assert kombination_finden([11, 24, 37, 50, 0], 13) == "Vierling"


def test_full_house():
    # drei 3er + zwei 6er
    assert kombination_finden([1, 14, 27, 4, 17], 13) == "Full House"


def test_flush():
    # 2, 5, 7, 9, K in kreuz
    assert kombination_finden([0, 3, 5, 7, 11], 13) == "Flush"


def test_straße():
    # 5, 6, 7, 8, 9 in gemischten Farben
    assert kombination_finden([3, 17, 31, 45, 7], 13) == "Straße"


def test_straße_mit_ass_unten():
    # A, 2, 3, 4, 5 in gemischten Farben
    assert kombination_finden([12, 13, 27, 41, 3], 13) == "Straße"


def test_drilling():
    assert kombination_finden([1, 14, 27, 4, 20], 13) == "Drilling"


def test_zwei_paare():
    # Beispiel-Hand: 6-blatt, 3-karo, 10-karo, 3-kreuz, 6-karo
    assert kombination_finden([17, 40, 47, 1, 43], 13) == "Zwei Paare"


def test_paar():
    assert kombination_finden([1, 14, 5, 20, 37], 13) == "Paar"


def test_hohe_karte():
    assert kombination_finden([0, 15, 30, 45, 11], 13) == "Hohe Karte"
