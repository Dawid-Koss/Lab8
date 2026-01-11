import numpy as np

macierz = np.random.randint(0, 51, size=(5, 5))
print(macierz)
print("\n")

wieksze = (macierz > 20).sum()
print(f"Liczba elementów większych niż 20: {wieksze}")

sr = macierz.mean()
print(f"Średnia całej tablicy: {sr:.2f}")