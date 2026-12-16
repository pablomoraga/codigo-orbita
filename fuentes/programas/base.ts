// ====== MICRO:BIT BASE (conectada por USB al ordenador del simulador) ======
// El simulador le envía «OK:n» al validar y «M:n:texto» con el mensaje (n = nº de equipo).
// La base lo retransmite por radio y solo lo muestra la brújula de ese equipo.
radio.setGroup(117)
radio.setFrequencyBand(42)
radio.setTransmitPower(7)
serial.redirectToUSB()
serial.setBaudRate(BaudRate.BaudRate115200)
basic.showIcon(IconNames.House)

serial.onDataReceived(serial.delimiters(Delimiters.NewLine), function () {
    let linea = serial.readUntil(serial.delimiters(Delimiters.NewLine)).trim()
    if (linea.indexOf("OK:") == 0) {
        for (let i = 0; i < 5; i++) {
            radio.sendString(linea.substr(0, 19))
            basic.pause(200)
        }
        basic.showIcon(IconNames.Yes)
    } else if (linea.indexOf("M:") == 0) {
        for (let i = 0; i < 2; i++) {
            radio.sendString(linea.substr(0, 19))
            basic.pause(200)
        }
        basic.showIcon(IconNames.Happy)
    }
})
