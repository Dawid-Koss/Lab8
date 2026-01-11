import numpy as np
lista = [128, 64, 32, 16, 8, 4, 2, 1]

wagi = np.array(lista)
print(wagi)

liczba_bin = np.array(np.random.randint( 2, size=8))
print(liczba_bin)

def wartosc_liczby_bin(wagi_arr, liczba_bin_arr):
    wartosc_dziesietna = np.sum(wagi_arr * liczba_bin_arr)
    return int(wartosc_dziesietna)

wartosc = wartosc_liczby_bin(wagi, liczba_bin)
print("Wynik to:", wartosc)

