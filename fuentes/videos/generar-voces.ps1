# Genera las voces del vídeo de Código Órbita con las voces en español instaladas en Windows
$ErrorActionPreference = "Stop"
Add-Type -AssemblyName System.Speech
$dir = Split-Path -Parent $MyInvocation.MyCommand.Path
$s = New-Object System.Speech.Synthesis.SpeechSynthesizer
$voces = $s.GetInstalledVoices() | Where-Object { $_.Enabled } | ForEach-Object { $_.VoiceInfo }
$voces | ForEach-Object { "$($_.Name) | $($_.Culture) | $($_.Gender)" } | Out-File -Encoding utf8 (Join-Path $dir "voces-instaladas.txt")
$v = $voces | Where-Object { $_.Culture.Name -eq "es-ES" } | Select-Object -First 1
if (-not $v) { $v = $voces | Where-Object { $_.Culture.Name -like "es-*" } | Select-Object -First 1 }
if (-not $v) { Write-Host "No hay ninguna voz en español instalada. Ajustes > Hora e idioma > Voz > Agregar voces > Español (España)." -ForegroundColor Red; Read-Host "Pulsa Intro para salir"; exit }
$s.SelectVoice($v.Name)
$s.Rate = -1
$fmt = New-Object System.Speech.AudioFormat.SpeechAudioFormatInfo(44100, [System.Speech.AudioFormat.AudioBitsPerSample]::Sixteen, [System.Speech.AudioFormat.AudioChannel]::Mono)
$textos = [ordered]@{
  "inicio1" = "Aquí la tripulación de la Estación Espacial Internacional. Una tormenta solar ha borrado nuestro programa de órbita."
  "inicio2" = "Estamos perdiendo altura. Antes de quedarnos a oscuras, partimos el programa de rescate en 7 fragmentos y los enviamos a la Tierra."
  "inicio3" = "Seis han llegado a radiobalizas escondidas en el Parque de las Ciencias. El séptimo está atrapado en la estación OMEGA: su antena se ha desconectado."
  "inicio4" = "Usad vuestra brújula de radio: cuantas más luces se encienden, más cerca estáis. Reunid los 7 fragmentos y enviadnos el programa."
  "inicio5" = "Contamos con vosotros, equipo de rescate. Corto y cambio."
  "final1" = "Aquí la tripulación de la Estación Espacial Internacional. Hemos recibido vuestro programa: la estación vuelve a su órbita."
  "final2" = "Habéis rastreado las radiobalizas, reparado la antena OMEGA y programado el rescate como un auténtico Control de Misión."
  "final3" = "Desde 400 kilómetros de altura: ¡gracias, equipo de rescate! Corto y cambio."
}
foreach ($k in $textos.Keys) {
  $f = Join-Path $dir ("voz-" + $k + ".wav")
  $s.SetOutputToWaveFile($f, $fmt)
  $s.Speak($textos[$k])
  $s.SetOutputToNull()
  Write-Host "Creado $f"
}
$s.Dispose()
Write-Host ""
Write-Host ("Listo. Voz usada: " + $v.Name) -ForegroundColor Green
Read-Host "Pulsa Intro para cerrar"
