numero1 = int(input("Ingrese el primer numero: "))
numero2 = int(input("Ingrese el numero 2: "))

try:

    resultado = numero1 // numero2
except ZeroDivisionError:
    while numero2 == 0:
        print("No se puede dividir por cero")
        numero2 = int(input("Ingrese el numero 2 otra vez: "))
    resultado = numero1 // numero2    
finally:
    print(f"El resultado de la division es: {resultado}")