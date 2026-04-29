# Explicación del JSON de Wokwi y del hardware

## 1) Qué describe el JSON

El JSON de Wokwi define una simulación con:

- 1 placa `wokwi-pi-pico` (la base del sistema).
- 1 `wokwi-membrane-keypad` (teclado matricial 4x4).
- LEDs y resistencias para visualizar salidas digitales.

En el fragmento compartido, aparecen algunos componentes de ejemplo (`led1`, resistencias `rp1..rp4`) y metadatos de posición visual (`top`, `left`, `rotate`) que solo afectan al editor de Wokwi, no a la lógica del programa.

## 2) Relación JSON ↔ firmware

En firmware (MicroPython), lo importante no son las coordenadas del editor sino:

- Qué GPIO se usan.
- Cómo se inicializan (entrada/salida, pull-up/pull-down).
- Cómo se ejecuta la lógica de lectura/escritura.

Por eso, la migración conserva exactamente los arreglos de pines del código Arduino:

- `ledPins = [11,10,9,8,7,6,5,4,3,2,28,27]`
- `rowPins = [26,22,21,20]`
- `colPins = [19,18,17,16]`

## 3) Equivalencias Arduino → MicroPython

- `pinMode(pin, OUTPUT)` → `Pin(pin, Pin.OUT)`
- `digitalWrite(pin, HIGH/LOW)` → `pin.value(1/0)`
- `delay(10)` → `utime.sleep_ms(10)`
- `Keypad.getKey()` → función de escaneo matricial manual `get_key()`

## 4) Comportamiento preservado

La migración mantiene la semántica original:

- Pulsar teclas numéricas y alfanuméricas activa los LEDs correspondientes.
- `9` y `0` operan sobre LEDs 1..8 en bloque.
- `*` y `#` operan sobre LEDs 9..12 en bloque.
- No existe autoapagado global tras cada tecla.

## 5) Consideraciones eléctricas

- Las columnas del keypad se leen con `PULL_DOWN`, por lo que en reposo leen `0`.
- Al activar una fila y presionar una tecla, la columna asociada se eleva a `1`.
- El antirrebote implementado por software evita múltiples detecciones por una sola pulsación.
