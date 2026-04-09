import time

def generuj_parametry_dh(bity):
    p = random_prime(2^bity - 1, lbound=2^(bity - 1))
    F = GF(p)
    g = F.random_element()
    while g == 0 or g.multiplicative_order() != p - 1:
        g = F.random_element()
    return int(p), int(g)

def zadanie_1_dh(bity):
    print("Zadanie 1: Protokół Diffiego-Hellmana")
    p, g = generuj_parametry_dh(bity)

    tajny_a = randint(2, p - 2)
    publiczny_a = power_mod(g, tajny_a, p)
    tajny_b = randint(2, p - 2)
    publiczny_b = power_mod(g, tajny_b, p)
    klucz_ab_a = power_mod(publiczny_b, tajny_a, p)
    klucz_ab_b = power_mod(publiczny_a, tajny_b, p)
    print(f"[DH-2] Klucz A: {klucz_ab_a}, Klucz B: {klucz_ab_b}")
    if klucz_ab_a == klucz_ab_b:
        print("[DH-2] Klucze zgodne - sukces.")

    tajny_c = randint(2, p - 2)
    publiczny_c = power_mod(g, tajny_c, p)
    ab = power_mod(publiczny_b, tajny_a, p)
    abc = power_mod(publiczny_c, tajny_a, p)
    klucz_a = power_mod(abc, tajny_b, p)
    bc = power_mod(publiczny_c, tajny_b, p)
    bca = power_mod(bc, tajny_a, p)
    ca = power_mod(publiczny_a, tajny_c, p)
    cab = power_mod(ca, tajny_b, p)
    print(f"[DH-3] Klucz A: {klucz_a}, Klucz B: {bca}, Klucz C: {cab}")
    if klucz_a == bca == cab:
        print("[DH-3] Klucze zgodne - sukces.")
    else:
        print("[DH-3] Blad - klucze niezgodne.")

def generuj_klucze_rsa(bity):
    polowa = bity // 2
    p = random_prime(2^polowa - 1, lbound=2^(polowa - 1))
    q = random_prime(2^polowa - 1, lbound=2^(polowa - 1))
    n = p * q
    fi = (p - 1) * (q - 1)
    e = 0
    while gcd(e, fi) != 1:
        e = randint(2, fi - 1)
    d = inverse_mod(e, fi)
    return e, d, n

def zadanie_2_rsa(wiadomosc, bity):
    print("Zadanie 2: RSA")
    e, d, n = generuj_klucze_rsa(bity)
    if wiadomosc > n:
        print("Blad: wiadomosc zbyt dluga.")
        return -1, -1, -1
    t_start = time.time()
    szyfrogram = power_mod(wiadomosc, e, n)
    t_szyfrowanie = time.time()
    odszyfrowane = power_mod(szyfrogram, d, n)
    t_odszyfrowanie = time.time()
    print(f"Wejscie: {wiadomosc}, Szyfrogram: {szyfrogram}, Odszyfrowane: {odszyfrowane}")
    return t_start, t_szyfrowanie, t_odszyfrowanie

def generuj_parametry_elgamal(bity):
    p = random_prime(2^bity - 1, lbound=2^(bity - 1))
    F = GF(p)
    g = F.random_element()
    while g == 0 or g.multiplicative_order() != p - 1:
        g = F.random_element()
    return int(p), int(g)

def generuj_klucze_elgamal(p, g):
    tajny = randint(2, p - 2)
    publiczny = power_mod(g, tajny, p)
    return tajny, publiczny

def zadanie_3_elgamal(wiadomosc, bity):
    print("Zadanie 3: ElGamal")
    p, g = generuj_parametry_elgamal(bity)
    x, h = generuj_klucze_elgamal(p, g)
    if wiadomosc > p:
        print("Blad: wiadomosc zbyt dluga.")
        return -1, -1, -1
    t_start = time.time()
    y = randint(2, p - 1)
    s = power_mod(h, y, p)
    c1 = power_mod(g, y, p)
    c2 = (wiadomosc * s) % p
    t_szyfrowanie = time.time()
    s2 = power_mod(c1, x, p)
    s2_inv = inverse_mod(s2, p)
    odszyfrowane = (c2 * s2_inv) % p
    t_odszyfrowanie = time.time()
    print(f"Wejscie: {wiadomosc}, Szyfrogram: [{c1}, {c2}], Odszyfrowane: {odszyfrowane}")
    return t_start, t_szyfrowanie, t_odszyfrowanie

def main():
    bity_dh = 256
    bity_rsa = 256
    wiadomosc = 86448

    zadanie_1_dh(bity_dh)
    print("\n")

    t1, t2, t3 = zadanie_2_rsa(wiadomosc, bity_rsa)
    print("\n")

    t4, t5, t6 = zadanie_3_elgamal(wiadomosc, bity_rsa)
    print("\nPorownanie czasow:")
    if t1 != -1:
        print(f"RSA: szyfrowanie = {t2 - t1:.4f}s, deszyfrowanie = {t3 - t2:.4f}s")
    if t4 != -1:
        print(f"ElGamal: szyfrowanie = {t5 - t4:.4f}s, deszyfrowanie = {t6 - t5:.4f}s")

main()
