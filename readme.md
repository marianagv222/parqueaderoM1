# Parqueadero 🚗🏍️

Script en Python para gestionar el ingreso, salida y cobro de vehículos en un parqueadero, calculando la tarifa según el tiempo estacionado.

## Características

- Registro de ingreso de vehículos (carro o moto).
- Registro de salida con cálculo automático del tiempo y valor a pagar.
- Visualización de los vehículos actualmente parqueados.
- Historial de todas las salidas registradas (placa, minutos y valor pagado).
- Validación de placas duplicadas y tipos de vehículo inválidos.

## Uso

Ejecuta el script desde la terminal:

```bash
python parqueadero.py
```

Verás un menú con las siguientes opciones:

```
1. Ingreso
2. Salida
3. Ver vehículos
4. Historial
5. Salir
```

### 1. Ingreso

Solicita la placa y el tipo de vehículo (`carro` o `moto`), y registra la hora de entrada.

### 2. Salida

Solicita la placa, calcula el tiempo transcurrido en minutos y el valor a pagar según la tarifa, y lo agrega al historial.

### 3. Ver vehículos

Muestra todos los vehículos que actualmente están dentro del parqueadero.

### 4. Historial

Muestra todas las salidas registradas: placa, minutos parqueados y valor pagado.

### 5. Salir

Termina la ejecución del programa.

## Tarifas

| Tipo de vehículo | Tarifa por minuto |
|-------------------|-------------------|
| Carro             | $100              |
| Moto              | $60               |

> Las tarifas se pueden modificar directamente en el diccionario `tarifas` dentro del script.

## Estructura del proyecto

```
parqueadero/
├── parqueadero.py   # Script principal
└── README.md        # Este archivo
```


