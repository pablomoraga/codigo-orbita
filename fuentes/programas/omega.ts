// ====== ESTACIÓN OMEGA · «CÓDIGO ÓRBITA» · RETO DE LA ANTENA (8 BORNAS) ======
// Las 2 estaciones OMEGA llevan este mismo programa. No usa la radio: solo comprueba las conexiones.
// Cada borna va con UN cable a la patita S de su pin del shield (nunca a V ni a G).
// La micro:bit nunca pone un pin a 1: solo a 0 por turnos. No hay cortocircuitos posibles.
const PALABRA = "ANTENA"
const NUMERO = "5"
const DIR_LCD = 39           // 39 = 0x27. Si la pantalla no muestra nada, prueba 63 (0x3F)

// Fila de ARRIBA:  verde, rojo, amarillo, azul        → P1, P2, P8, P9
// Fila de ABAJO:   amarillo, azul, verde, rojo        → P13, P14, P15, P16
const PINES: DigitalPin[] = [DigitalPin.P1, DigitalPin.P2, DigitalPin.P8, DigitalPin.P9,
    DigitalPin.P13, DigitalPin.P14, DigitalPin.P15, DigitalPin.P16]
// SOLUCIÓN: para cada borna de arriba (0..3), qué borna de abajo (0..3) le toca
//   verde → azul (1) · rojo → amarillo (0) · amarillo → verde (2) · azul → rojo (3)
const SOLUCION = [1, 0, 2, 3]
// =============================================================================

I2C_LCD1602.LcdInit(DIR_LCD)
I2C_LCD1602.BacklightOn()

// Deja un pin «escuchando» con su resistencia interna a 1 (pull-up)
function escuchar(p: DigitalPin) {
    pins.digitalReadPin(p)
    pins.setPull(p, PinPullMode.PullUp)
}
for (let i = 0; i < 8; i++) escuchar(PINES[i])

// Mira qué bornas están unidas entre sí. Devuelve una matriz 8×8 (1 = unidas)
function explorar(): number[] {
    let m: number[] = []
    for (let k = 0; k < 64; k++) m.push(0)
    for (let i = 0; i < 8; i++) {
        pins.digitalWritePin(PINES[i], 0)        // esta borna «habla» (a 0)
        control.waitMicros(200)
        for (let j = 0; j < 8; j++) {
            if (j != i && pins.digitalReadPin(PINES[j]) == 0) {
                m[i * 8 + j] = 1
                m[j * 8 + i] = 1
            }
        }
        escuchar(PINES[i])                        // vuelve a escuchar
    }
    return m
}

// Traduce la matriz a un estado del reto
// Devuelve: "VACIO", "MAL", "FALTAN:k", "OK:c" (c correctas de 4) o "RESUELTO"
function evaluar(m: number[]): string {
    let cables = 0
    let destino = [-1, -1, -1, -1]
    for (let i = 0; i < 8; i++) {
        for (let j = i + 1; j < 8; j++) {
            if (m[i * 8 + j] == 1) {
                cables++
                if ((i < 4) == (j < 4)) return "MAL"      // dos bornas de la misma fila
                if (destino[i] >= 0) return "MAL"          // una borna con dos cables
                destino[i] = j - 4
            }
        }
    }
    // una borna de abajo con dos cables
    for (let a = 0; a < 4; a++) for (let b = a + 1; b < 4; b++)
        if (destino[a] >= 0 && destino[a] == destino[b]) return "MAL"
    if (cables == 0) return "VACIO"
    if (cables < 4) return "FALTAN:" + cables
    let bien = 0
    for (let t = 0; t < 4; t++) if (destino[t] == SOLUCION[t]) bien++
    if (bien == 4) return "RESUELTO"
    return "OK:" + bien
}

function pantalla(l1: string, l2: string) {
    I2C_LCD1602.clear()
    I2C_LCD1602.ShowString(l1, 0, 0)
    I2C_LCD1602.ShowString(l2, 0, 1)
}

let estado = ""
let candidato = ""
let repeticiones = 0

basic.forever(function () {
    let e = evaluar(explorar())
    // Antirrebote: el estado tiene que repetirse 3 veces seguidas (unos 0,4 s)
    if (e == candidato) repeticiones++
    else { candidato = e; repeticiones = 1 }
    if (repeticiones == 3 && e != estado) {
        estado = e
        if (e == "VACIO") {
            pantalla("ANTENA OMEGA", "Poned 4 cables")
            basic.showIcon(IconNames.Diamond)
        } else if (e == "MAL") {
            pantalla("CABLE MAL PUESTO", "Une arriba-abajo")
            basic.showIcon(IconNames.No)
            music.playTone(196, music.beat(BeatFraction.Half))
        } else if (e.indexOf("FALTAN") == 0) {
            pantalla("Cables: " + e.split(":")[1] + "/4", "Faltan cables")
            basic.showNumber(parseInt(e.split(":")[1]))
        } else if (e.indexOf("OK") == 0) {
            pantalla("CANALES OK: " + e.split(":")[1] + "/4", "Revisad pistas")
            basic.showIcon(IconNames.Confused)
            music.playTone(262, music.beat(BeatFraction.Quarter))
            music.playTone(196, music.beat(BeatFraction.Half))
        } else if (e == "RESUELTO") {
            pantalla("ORDEN: " + PALABRA, "NUMERO: " + NUMERO)
            basic.showIcon(IconNames.Yes)
            music.playMelody("C5 E5 G5 C5 G5 C5 - - ", 280)
        }
    }
    basic.pause(120)
})
