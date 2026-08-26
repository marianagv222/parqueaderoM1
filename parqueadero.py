from datetime import datetime

vehiculos = {}
tarifas = {"carro": 100, "moto": 60}

while True:
    print("\n--- PARQUEADERO ---")
    print("1. Ingreso")
    print("2. Salida")
    print("3. Ver vehículos")
    print("4. Historial")
    print("5. Salir")
    opcion = input("Opcion: ")

    if opcion == "1":
        placa = input("Placa: ").upper()
        tipo = input("Tipo (carro/moto): ").lower()
        if placa in vehiculos:
            print("Ese vehículo ya está registrado.")
        elif tipo not in tarifas:
            print("Tipo inválido.")
        else:
            vehiculos[placa] = {"tipo": tipo, "hora": datetime.now()}
            print("Ingreso registrado.")
    elif opcion == "5":
        print("Hasta luego.")
        break
    else:
        print("Opcion invalida.")