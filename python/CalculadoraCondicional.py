print("---------------------------------------------")
print("              Mi calculadora chafita 67")
print("---------------------------------------------")

while True:
    print("")
    print("¿Que operacion quieres hacer mi sic seben?")
    print("1. sumar bien pro")
    print("2. restar  como ella te resto de su vida")
    print("3. multiplicar ")
    print("4. división ")
    print("5. potencia ")
    print("6. radicacion ")
    print("7. salir ")
    print("----------------------------------------")

    opción= input("Elije una opcion: ")

    if opción == "1":
        num1 = input("ingresa un numero: ")
        num1 = int(num1)
        num2 = input("ingresa un número: ")
        num2 = int(num2)
        print("resultado de la suma pro: ",num1+num2)
    elif opción == "2":
        num1 = input("ingresa un numero: ")
        num1 = int(num1)
        num2 = input("ingresa un numero: ")
        num2 = int(num2)
        print("resultado de la resta pro: ",num1-num2)

    elif opción == "3":
        num1 = input("ingresa un numero: ")
        num1 = int(num1)
        num2 = input("ingresa un numero: ")
        num2 = int(num2)
        print("resultado de la multiplicación: ",num1*num2)

    elif opción == "4":
        num1 = input("ingresa un numero: ")
        num1 = int(num1)
        num2 = input("ingresa un numero: ")
        num2 = int(num2)
        print("resultado de la divición : ",num1/num2)

    elif opción == "5":
        num1 = input("ingresa un numero: ")
        num1 = int(num1)
        num2 = input("ingresa un numero: ")
        num2 = int(num2)
        print("el resultado de la potencia: ",num1**num2)

    elif opción == "6":
        num1 = input("ingresa un numero: ")
        num1 = int(num1)
        num2 = input("ingresa un numero: ")
        num2 = int(num2)
        print("el resultado de la radicación es: ",num1**(1/num2))

    elif opción == "7":
        print("----------¡GRACIAS POR USAR LA CALCULADOR BIEN PRO!----------")
        break

    else:
        print("opción incorrecta. intenta nuevamente.")

print("----------------------------------------")
print("---------HASTA PRONTO MI SIC SEBEN------") 
print("----------------------------------------")                    
        