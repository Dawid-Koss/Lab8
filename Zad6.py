import numpy as np

#a
a = np.zeros((3, 3), dtype=int)
a[2, :] = 1
print(a)
print()


#b
b= np.zeros((3, 3), dtype=int)
b[1:, 1] = 1
print(b)
print()

#c
c = np.zeros((3, 3), dtype=int)
c[1:, :] = 1
print(c)
print()

#d
d = np.zeros((3, 3), dtype=int)
d[:2, ::2] = 1
print(d)
print()

#e
e = np.zeros((3, 3), dtype=int)
e[1:, 1:] = 1
print(e)