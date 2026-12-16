// ====== BRÚJULA (RASTREADOR DE RADIO) «CÓDIGO ÓRBITA» ======
const EQUIPO = __EQUIPO__  // Cambia en cada brújula (1 a 6). Se ve al encender y con A+B
const GRUPO = 117
const UMBRAL_CERCA = -60    // Señal mayor que esto = «súper cerca» (≈ 1 m): parpadean los 25 LED
const UMBRAL_GUARDAR = -65  // Solo se guardan comandos recibidos así de cerca (evita guardar los de otro equipo)
const SONIDO_RADAR = false  // true = pitidos de radar (mejor desactivado dentro del museo)
// ===========================================================

radio.setGroup(GRUPO)
radio.setFrequencyBand(42)
music.setVolume(60)

let mejorLetra = ""
let mejorRssi = -128      // señal suavizada de la baliza más cercana
let ultimaSenal = 0
let mensaje = ""
let letras: string[] = []   // comandos guardados (en memoria: se borran al apagar)
let textos: string[] = []
let celebrar = false
let textoBase = ""
let parpadeo = false

radio.onReceivedString(function (msg: string) {
    let rssi = radio.receivedPacket(RadioPacketProperty.SignalStrength)
    let p = msg.split(":")
    if (p[0] == "B" && p.length >= 2) {
        let caducada = control.millis() - ultimaSenal > 2500
        if (p[1] == mejorLetra && !caducada) {
            // Misma baliza: media suave para que el nivel no dé saltos
            mejorRssi = Math.round(mejorRssi * 0.6 + rssi * 0.4)
            ultimaSenal = control.millis()
        } else if (rssi > mejorRssi + 3 || caducada) {
            mejorLetra = p[1]
            mejorRssi = rssi
            ultimaSenal = control.millis()
        }
    } else if (p[0] == "C" && p.length >= 4 && rssi > UMBRAL_GUARDAR) {
        guardar(p[1], p[2] + " " + p[3])
    } else if (p[0] == "OK" && p.length >= 2 && p[1] == "" + EQUIPO) {
        celebrar = true          // solo celebra la brújula del equipo que ha validado
    } else if (p[0] == "M" && p.length >= 3 && p[1] == "" + EQUIPO) {
        textoBase = msg.substr(3 + p[1].length)   // texto tras «M:n:»
    }
})

// Guarda un comando (si ya estaba, no lo repite) y avisa con una melodía
function guardar(letra: string, texto: string) {
    if (letras.indexOf(letra) >= 0) return
    letras.push(letra)
    textos.push(texto)
    music.playTone(1047, music.beat(BeatFraction.Eighth))
    music.playTone(1568, music.beat(BeatFraction.Quarter))
    mensaje = texto
}

function senalViva(): boolean {
    return mejorLetra != "" && control.millis() - ultimaSenal < 2500
}

// B: repasar los comandos guardados (cuántos y cuáles)
input.onButtonPressed(Button.B, function () {
    if (letras.length == 0) {
        mensaje = "0"
    } else {
        let resumen = "" + letras.length + ":"
        for (let i = 0; i < textos.length; i++) {
            resumen = resumen + " " + textos[i]
        }
        mensaje = resumen
    }
})

// A+B: muestra el número de equipo
input.onButtonPressed(Button.AB, function () {
    mensaje = "EQ" + EQUIPO
})

// Tocar el logo: letra de la baliza más cercana y su señal (para calibrar)
input.onLogoEvent(TouchButtonEvent.Pressed, function () {
    if (senalViva()) mensaje = mejorLetra + " " + mejorRssi
    else mensaje = "--"
})

// Dibuja un nivel de 0 a 5 filas que sube desde abajo
function dibujarNivel(filas: number) {
    for (let y = 0; y < 5; y++) {
        for (let x = 0; x < 5; x++) {
            if (4 - y < filas) led.plot(x, y)
            else led.unplot(x, y)
        }
    }
}

mensaje = "EQ" + EQUIPO

basic.forever(function () {
    if (celebrar) {
        celebrar = false
        for (let i = 0; i < 3; i++) {
            basic.showIcon(IconNames.Heart)
            basic.showIcon(IconNames.SmallHeart)
        }
        music.playMelody("C5 E5 G5 C5 - G5 C5 - ", 240)
        basic.showString("EEI EN ORBITA")
        return
    }
    if (textoBase != "") {
        let t = textoBase
        textoBase = ""
        basic.showString(t)
        return
    }
    if (mensaje != "") {
        let m = mensaje
        mensaje = ""
        basic.showString(m)
        return
    }
    if (!senalViva()) {
        // Sin señal: punto central parpadeante
        mejorRssi = -128
        mejorLetra = ""
        basic.clearScreen()
        led.plot(2, 2)
        basic.pause(300)
        led.unplot(2, 2)
        basic.pause(300)
        return
    }
    if (mejorRssi > UMBRAL_CERCA) {
        // ¡Súper cerca! Los 25 LED parpadean a la vez: la baliza está aquí
        parpadeo = !parpadeo
        if (parpadeo) dibujarNivel(5)
        else basic.clearScreen()
        if (SONIDO_RADAR && parpadeo) music.playTone(1760, music.beat(BeatFraction.Sixteenth))
        basic.pause(150)
        return
    }
    // Nivel que sube o baja: de -95 (lejos, 1 fila) a UMBRAL_CERCA (cerca, 5 filas)
    let filas = Math.constrain(Math.round(pins.map(mejorRssi, -95, UMBRAL_CERCA, 0, 5)), 0, 5)
    if (filas == 0) filas = 1   // con señal, siempre al menos una fila
    dibujarNivel(filas)
    if (SONIDO_RADAR) music.playTone(400 + filas * 150, music.beat(BeatFraction.Sixteenth))
    basic.pause(200)
})
