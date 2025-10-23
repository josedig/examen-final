sumatotal = 0                

while True:
    numero = int(input("ingresa el numero (si ingresas 0 se termina)" ))

    if numero == 0:
        break

    sumatotal += numero

    print("La suma total de los numeros ingresados es: ", sumatotal)