# Control de LEDs con Teclado 4x4 en Raspberry Pi Pico W (MicroPython)

Este proyecto migra una implementación original en **C++/Arduino** a **MicroPython** para la **Raspberry Pi Pico W (RP2040)**, manteniendo exactamente el mismo comportamiento funcional: usar un teclado matricial 4x4 para controlar 12 LEDs.

## Estructura del repositorio

```text
.
├── README.md
├── docs/
│   ├── wiring.md
│   └── explicacion.md
└── src/
    └── main.py
```

## Objetivo funcional

Al pulsar teclas del keypad 4x4:

- `1`..`8`: encienden individualmente los LEDs 1..8.
- `9`: enciende los LEDs 1..8.
- `0`: apaga los LEDs 1..8.
- `A`..`D`: encienden individualmente los LEDs 9..12.
- `*`: enciende los LEDs 9..12.
- `#`: apaga los LEDs 9..12.

> Nota: El comportamiento es acumulativo (no se apagan otros LEDs automáticamente), igual que en el código Arduino original.

## Requisitos

- Raspberry Pi Pico W.
- Firmware MicroPython para RP2040.
- Teclado matricial 4x4.
- 12 LEDs.
- 12 resistencias para LEDs (recomendado 220Ω a 1kΩ según montaje).
- Cables de conexión.

## GPIO usados

- LEDs (12): `GP11, GP10, GP9, GP8, GP7, GP6, GP5, GP4, GP3, GP2, GP28, GP27`
- Filas keypad (4): `GP26, GP22, GP21, GP20`
- Columnas keypad (4): `GP19, GP18, GP17, GP16`

## Cómo cargar y ejecutar

1. Copia `src/main.py` a la Pico W (como `main.py`).
2. Reinicia la placa.
3. Verifica que al presionar teclas del keypad se cumpla el mapeo descrito arriba.

## Detalles técnicos

- El escaneo del teclado se implementa manualmente (sin librería externa tipo `Keypad.h`):
  - Filas configuradas como salida.
  - Columnas configuradas como entrada con `PULL_DOWN`.
  - Se activa una fila por vez y se leen columnas.
- Se aplica antirrebote simple por espera de liberación + retardo corto.
- Se incluye un `sleep_ms(10)` al final del ciclo principal, equivalente al `delay(10)` original.

## Archivos de documentación

- `docs/wiring.md`: detalle de conexiones eléctricas y distribución de pines.
- `docs/explicacion.md`: explicación del diagrama Wokwi JSON y decisiones de migración.
