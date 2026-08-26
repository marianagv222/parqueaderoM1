vehiculos = {}
tarifas = {"carro": 100, "moto": 60}

while True:
    print("\n--- PARQUEADERO ---")
    print("1. Ingreso")
    print("2. Salida")
    print("3. Ver vehículos")
    print("4. Historial")
    print("5. Salir")
    opcion = input("Opción: ")

    if opcion == "5":
        print("Hasta luego.")
        break
    else:
        print("Opción inválida.")