import matplotlib.pyplot as plt
x = [0, 1, 2, 3, 4, 5]
y = [0, 5, 10, 20, 20,20]
plt.title('Stosunek prędkości pojazdu do czasu')
plt.xlabel('Czas [s]')
plt.ylabel('Prędkość chwilowa[km/h]')
plt.grid(True)
plt.scatter(x, y)
plt.show()
