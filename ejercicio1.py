frutas = ["manzana", "banana", "naranja", "uva"]

'''Agrega 
"pera" al final de la lista
Inserta "kiwi" en la segunda posición (índice 1)
Elimina "banana"
Ordena la lista alfabéticamente
Invierte el orden de la lista
Cuenta cuántas veces aparece "uva" en la lista
Copia la lista y luego limpia la lista original
'''

#1 
frutas.append("Pera")
print(frutas)

#2
frutas.insert(2, "Kiwi")
print(frutas)

#3
frutas.remove("banana")
print(frutas)

#4
frutas.sort()
print(frutas)

#5
frutas.sort(reverse=True)
print(frutas)

#6
print(frutas.count("uva"))

#7
frutas1 = frutas.copy()
print(frutas1)
frutas.clear()
print(frutas)