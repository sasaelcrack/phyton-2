#registro de usuario:crear un algoritmo que permita registrar los datos de un usuario el programa debe solicitar nombre edad y ciudad de residencia luego mostrar un mensaje personalizado con el siguiente formato: "hola [edad] años y vives en [ciudad]." validar que la edad sea un numero positivo
print("=====================================")
print("registro de usuario")
print("creado por samuel salazar nanclares")
print("======================================\n")

 
nombre = input("Ingrese su nombre: ")

while not nombre:
    print("Error: El nombre no puede estar vacío.")
    nombre = input("Ingrese su nombre: ")

edad_valida = False
edad = 0

while not edad_valida:
    try:
        edad = int(input("Ingrese su edad: "))
        
        if edad <= 0:
            print("Error: La edad debe ser un numero positivo.")
        elif edad > 150:
            print("Error: Por favor ingrese una edad valida.")
        else:
            edad_valida = True
    except ValueError:
        print("Error: Debe ingresar un numero valido para la edad.")


ciudad = input("Ingrese su ciudad de residencia: ")

while not ciudad:
    print("Error: La ciudad no puede estar vacia.")
    ciudad = input("Ingrese su ciudad de residencia: ")



print("="*50)
print("Hola " + nombre + ", tienes " + str(edad) + " años y vives en " + ciudad + ".")
print("="*50)