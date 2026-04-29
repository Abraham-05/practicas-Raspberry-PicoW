from machine import Pin
import utime

# --- Configuración de pines (idéntica al diseño original) ---
LEDS = 12
ROWS = 4
COLS = 4

KEYS = [
    ['1', '2', '3', 'A'],
    ['4', '5', '6', 'B'],
    ['7', '8', '9', 'C'],
    ['*', '0', '#', 'D']
]

led_pins_num = [11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 28, 27]
row_pins_num = [26, 22, 21, 20]
col_pins_num = [19, 18, 17, 16]

# Inicialización de LEDs
leds = [Pin(pin, Pin.OUT) for pin in led_pins_num]
for led in leds:
    led.value(0)

# Inicialización keypad
rows = [Pin(pin, Pin.OUT) for pin in row_pins_num]
cols = [Pin(pin, Pin.IN, Pin.PULL_DOWN) for pin in col_pins_num]

for row in rows:
    row.value(0)


def get_key():
    """Escaneo de teclado 4x4. Devuelve tecla o None."""
    for r in range(ROWS):
        rows[r].value(1)
        utime.sleep_us(50)

        for c in range(COLS):
            if cols[c].value() == 1:
                key = KEYS[r][c]

                # Esperar liberación para evitar repeticiones por pulsación sostenida
                while cols[c].value() == 1:
                    utime.sleep_ms(1)

                rows[r].value(0)
                utime.sleep_ms(20)  # antirrebote
                return key

        rows[r].value(0)

    return None


def handle_key(key):
    if key == '1':
        leds[0].value(1)
    elif key == '2':
        leds[1].value(1)
    elif key == '3':
        leds[2].value(1)
    elif key == '4':
        leds[3].value(1)
    elif key == '5':
        leds[4].value(1)
    elif key == '6':
        leds[5].value(1)
    elif key == '7':
        leds[6].value(1)
    elif key == '8':
        leds[7].value(1)
    elif key == '9':
        for i in range(8):
            leds[i].value(1)
    elif key == '0':
        for i in range(8):
            leds[i].value(0)
    elif key == 'A':
        leds[8].value(1)
    elif key == 'B':
        leds[9].value(1)
    elif key == 'C':
        leds[10].value(1)
    elif key == 'D':
        leds[11].value(1)
    elif key == '*':
        for i in range(8, 12):
            leds[i].value(1)
    elif key == '#':
        for i in range(8, 12):
            leds[i].value(0)


while True:
    k = get_key()
    if k is not None:
        handle_key(k)

    utime.sleep_ms(10)
