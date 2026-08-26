from datetime import datetime

historial = []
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

##opcion 1 "ingreso"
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

##opcion 2"salida"
    elif opcion == "2":
        placa = input("Placa: ").upper()
        if placa not in vehiculos:
            print("Vehículo no encontrado.")
        else:
            datos = vehiculos.pop(placa)
            minutos = max(1, int((datetime.now() - datos["hora"]).total_seconds() / 60))
            valor = minutos * tarifas[datos["tipo"]]
            historial.append({
                "placa": placa,
                "minutos": minutos,
                "valor": valor
            })
            print("Tiempo:", minutos, "minutos")
            print("Total a pagar: $", valor)
##opcion 3 "ver vehiculos"
    elif opcion == "3":
        if not vehiculos:
            print("No hay vehículos.")
        else:
            for placa, datos in vehiculos.items():
                print(placa, "-", datos["tipo"])
#opcion 4 "historial de salidas"
    elif opcion == "4":
        if not historial:
            print("No hay historial.")
        else:
            for dato in historial:
                print(dato["placa"], "-", dato["minutos"], "min - $", dato["valor"])
##opcion salir 
    elif opcion == "5":
        print("Hasta luego.")
        break
    else:
        print("Opcion invalida.")