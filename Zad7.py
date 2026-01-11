import numpy as np

macierz = np.zeros((5, 5), dtype=int)

macierz[0, :] = 1
macierz[-1, :] = 1
macierz[:, 0] = 1
macierz[:, -1] = 1

print(macierz)
print("\n")

def zmiana(m):
    return 1 - m

odwrocona = zmiana(macierz)
print(odwrocona)