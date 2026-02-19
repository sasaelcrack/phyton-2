#calculadora basica desarrollar una calculadora simple que solicite al usuario dos numeros y una operacion matematica (+, -, *, /).el algortimo debe realizar la operacion correspondiente y mostrar el resultado incluir validacion para evitar la division por cero mostrando un mensaje de error en ese caso
print("=====================================")
print("calculadora basica")
print("creado por samuel salazar nanclares")
print("======================================")


numero1_valido = False
numero1 = 0

while not numero1_valido:
    try:
        numero1 = float(input("Ingrese el primer numero: "))
        numero1_valido = True
    except ValueError:
        print("Error: Debe ingresar un numero valido.")


numero2_valido = False
numero2 = 0

while not numero2_valido:
    try:
        numero2 = float(input("Ingrese el segundo numero: "))
        numero2_valido = True
    except ValueError:
        print("Error: Debe ingresar un numero valido.")


operacion_valida = False
operacion = ""

while not operacion_valida:
    operacion = input("Ingrese la operacion (+, -, *, /): ")
    
    if operacion == "+" or operacion == "-" or operacion == "*" or operacion == "/":
        operacion_valida = True
    else:
        print("Error: Operacion no valida. Use +, -, * o /")


resultado = 0

if operacion == "+":
    resultado = numero1 + numero2
    print("="*50)
    print("Resultado: " + str(numero1) + " + " + str(numero2) + " = " + str(resultado))
    print("="*50)

elif operacion == "-":
    resultado = numero1 - numero2
    print("="*50)
    print("Resultado: " + str(numero1) + " - " + str(numero2) + " = " + str(resultado))
    print("="*50)

elif operacion == "*":
    resultado = numero1 * numero2
    print("="*50)
    print("Resultado: " + str(numero1) + " * " + str(numero2) + " = " + str(resultado))
    print("="*50)

elif operacion == "/":
    if numero2 == 0:
        print("="*50)
        print("ERROR: No se puede dividir por cero.")
        print("="*50)
    else:
        resultado = numero1 / numero2
        print("="*50)
        print("Resultado: " + str(numero1) + " / " + str(numero2) + " = " + str(resultado))
        print("="*50)