def sumar_rango(lista, pi, pf):
    if pi > pf:
        return 0

    return lista[pi - 1] + sumar_rango(lista, pi + 1, pf)


cantidad = int(input("Ingrese la cantidad de numeros: "))

lista = []

for i in range(cantidad):
    numero = int(input("Ingrese numero: "))
    lista.append(numero)

print("Lista ingresada:")
print(lista)

pi = int(input("Ingrese la posicion inicial: "))
pf = int(input("Ingrese la posicion final: "))

if pi < 1 or pf > len(lista) or pi > pf:
    print("Las posiciones ingresadas no son validas.")
else:
    resultado = sumar_rango(lista, pi, pf)
    print("Suma entre las posiciones indicadas:", resultado)