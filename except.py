resultado = 0

try:
    numero1 = int(input("Ingrese el primer num: "))
    numero2 = int(input("Ingrese el segundo num: "))

    try:
        resultado = numero1 // numero2
    except ZeroDivisionError:
        print("No se puede dividir por cero") 
        numero2 = int(input("Ingrese el segundo num otra vez: "))   
        #se elimina el while pq es redundante
        #si el usuario vuelve a poner 0 el try exterioir lo capturará
        resultado = numero1 // numero2
except ValueError:
    print("Lo que ingrese debe ser numerico")  
    numero1 = int(input("Ingrese el primer num: "))
    numero2 = int(input("Ingrese el segundo num: "))
    resultado = numero1 // numero2
