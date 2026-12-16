// ====== BALIZA «CÓDIGO ÓRBITA» ======
// Cambia SOLO estas 4 líneas en cada baliza (ver tabla de la guía)
const NOMBRE = "__NOMBRE__"
const LETRA = "__LETRA__"
const PALABRA = "__PALABRA__"
const NUMERO = "__NUMERO__"
// ====================================

const GRUPO = 117
const BOTON = DigitalPin.P1        // Pulsador arcade: COM → S y NO → G del pin 1 del escudo
const TIEMPO_COMANDO = 20000       // ms que se muestra el comando tras pulsar
const DIR_LCD = 39                 // 39 = 0x27. Si la pantalla no muestra nada, prueba 63 (0x3F)

radio.setGroup(GRUPO)
radio.setFrequencyBand(42)
radio.setTransmitPower(6)
pins.setPull(BOTON, PinPullMode.PullUp)
I2C_LCD1602.LcdInit(DIR_LCD)

let encendida = false
let apagarEn = 0

// Pantalla apagada (sin luz ni texto) y matriz apagada
function apagar() {
    encendida = false
    I2C_LCD1602.clear()
    I2C_LCD1602.BacklightOff()
    basic.clearScreen()
}

// Muestra el comando en dos líneas fijas (16 caracteres como máximo cada una)
function mostrarComando() {
    I2C_LCD1602.BacklightOn()
    I2C_LCD1602.clear()
    I2C_LCD1602.ShowString("BALIZA " + NOMBRE, 0, 0)
    I2C_LCD1602.ShowString("Fragmento:", 0, 1)
    basic.showString(LETRA)
    music.playTone(988, music.beat(BeatFraction.Eighth))
    music.playTone(1319, music.beat(BeatFraction.Quarter))
    basic.pause(2500)
    I2C_LCD1602.clear()
    I2C_LCD1602.ShowString("ORDEN: " + PALABRA, 0, 0)
    I2C_LCD1602.ShowString("NUMERO: " + NUMERO, 0, 1)
    encendida = true
    apagarEn = control.millis() + TIEMPO_COMANDO
    // Complemento: envía el comando por radio. Solo lo guardan las brújulas que están pegadas a la baliza.
    for (let i = 0; i < 3; i++) {
        radio.sendString("C:" + LETRA + ":" + PALABRA + ":" + NUMERO)
        basic.pause(100)
    }
}

apagar()

// Latido: la baliza anuncia que existe cada segundo; las brújulas lo usan como radar
loops.everyInterval(1000, function () {
    radio.sendString("B:" + LETRA)
})

basic.forever(function () {
    if (pins.digitalReadPin(BOTON) == 0) {
        if (encendida) {
            apagarEn = control.millis() + TIEMPO_COMANDO   // ya se ve: solo alarga el tiempo
        } else {
            mostrarComando()
        }
    }
    if (encendida && control.millis() > apagarEn) {
        apagar()
    }
    basic.pause(50)
})
