import matplotlib.pyplot as plt
kategorie = ['Procesor', 'Dysk', 'Ram', 'Plyta']
udzial = [10, 25, 40, 10]
plt.pie(udzial, labels=kategorie,
autopct='%1.f%%', startangle=90,
colors=['skyblue', 'lightgreen',
'lightcoral', 'gold'])
plt.title('Całkowita sprzedaż')
plt.show()