# Wiring: Raspberry Pi Pico W + Keypad 4x4 + 12 LEDs

## 1) Conexión de LEDs

Cada LED debe conectarse con su resistencia limitadora de corriente en serie.

### Mapeo LED → GPIO

| LED lógico | GPIO Pico W |
|---|---|
| LED1 | GP11 |
| LED2 | GP10 |
| LED3 | GP9 |
| LED4 | GP8 |
| LED5 | GP7 |
| LED6 | GP6 |
| LED7 | GP5 |
| LED8 | GP4 |
| LED9 | GP3 |
| LED10 | GP2 |
| LED11 | GP28 |
| LED12 | GP27 |

### Esquema recomendado por LED

- `GPIO -> Resistencia -> Ánodo LED`
- `Cátodo LED -> GND`

Con esta topología, escribir `1` en el GPIO enciende el LED.

## 2) Conexión del keypad matricial 4x4

### Filas (Rows)

| Fila keypad | GPIO Pico W |
|---|---|
| R1 | GP26 |
| R2 | GP22 |
| R3 | GP21 |
| R4 | GP20 |

### Columnas (Cols)

| Columna keypad | GPIO Pico W |
|---|---|
| C1 | GP19 |
| C2 | GP18 |
| C3 | GP17 |
| C4 | GP16 |

## 3) Lógica de escaneo usada

1. Todas las filas se mantienen en `0`.
2. Se activa una fila a `1`.
3. Se leen las 4 columnas.
4. Si una columna está en `1`, la tecla es la intersección fila-columna.
5. Se desactiva la fila y se continúa.

Matriz de teclas:

```text
[ ['1', '2', '3', 'A'],
  ['4', '5', '6', 'B'],
  ['7', '8', '9', 'C'],
  ['*', '0', '#', 'D'] ]
```

## 4) Recomendaciones prácticas

- Compartir **GND común** entre todos los elementos.
- Confirmar polaridad de cada LED.
- Si hay pulsaciones fantasma por cableado, revisar longitud/orden de cables y conexiones firmes.
