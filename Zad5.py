import numpy as np
macierz = np.random.randint(1,51, size=(5,5))

print(macierz)

maxw = macierz.max()
print(maxw, "Największa wartość")

minw = macierz.min()
print(minw, "Najmniejsza wartość")

max_wie = np.max(macierz, axis=1)
print(max_wie,"Max wartości w wierszach")

max_kol = np.max(macierz, axis=0)
print(max_kol,"Max wartości w kolumnach")

sum_wie = np.sum(macierz, axis=1)
print(sum_wie, "Suma wartości wierszy")
