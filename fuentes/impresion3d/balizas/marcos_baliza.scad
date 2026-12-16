// =====================================================================
//  CÓDIGO ÓRBITA · Marcos para la baliza en caja IKEA GLIS (17 × 10 × 8 cm)
//
//  PIEZAS (cambia PARTE y exporta cada una a STL):
//    "lcd"    → embellecedor de la pantalla LCD 1602 (pared frontal)
//    "ranura" → marco de la ranura de la tapa por donde asoma la micro:bit
//
//  Ambas se imprimen con la cara vista hacia ABAJO (en la cama), sin soportes.
// =====================================================================

PARTE = "bandeja";  // "bandeja" | "lcd" | "ranura" | "pulsador" | "placa"
BALIZA = 0;         // 0 ALFA · 1 BETA · 2 GAMMA · 3 DELTA · 4 ÉPSILON · 5 ZETA
NOMBRES = ["ALFA","BETA","GAMMA","DELTA","ÉPSILON","ZETA"];
NOMBRES_MARCO = ["Baliza Alfa","Baliza Beta","Baliza Gamma","Baliza Delta","Baliza Épsilon","Baliza Zeta"];
LETRAS  = ["Α","Β","Γ","Δ","Ε","Ζ"];   // letras griegas mayúsculas
FUENTE  = "Liberation Sans:style=Bold";

$fn = 48;
EPS = 0.01;
GROSOR = 3.0;       // grosor máximo de los marcos

module rrect(w,h,r){ offset(r) square([w-2*r,h-2*r],center=true); }

// ---------------------------------------------------------------------
//  1) MARCO DE LA LCD 1602 (módulo HW-61)
//     La parte frontal de la pantalla (72 × 25 mm) atraviesa la pared de la
//     caja y este marco; la placa (PCB) queda dentro, sujeta con 4 tornillos
//     M3 de cabeza redonda en los agujeros de la placa (75 × 31 mm).
//     Sin avellanado: con un orificio de 72 × 25 no queda sitio para la
//     cabeza avellanada entre el agujero y la ventana.
// ---------------------------------------------------------------------
LCD_AGUJ_X = 75;    // separación entre agujeros (horizontal)
LCD_AGUJ_Y = 31;    // separación entre agujeros (vertical)
LCD_PANT_W = 72;    // lo que sobresale la pantalla (medido)
LCD_PANT_H = 25;
LCD_HOLG   = 0.2;   // holgura por lado para que entre sin forzar
LCD_VENT_W = LCD_PANT_W + 2*LCD_HOLG;   // 72,4 mm
LCD_VENT_H = LCD_PANT_H + 2*LCD_HOLG;   // 25,4 mm
LCD_MARCO_W = 92;   // tamaño exterior del marco
LCD_MARCO_H = 52;
AGUJ_D  = 3.3;      // paso del tornillo M3
AVELL_D = 6.4;      // avellanado (solo se usa en el marco de la ranura)

module marco_lcd(){
    difference(){
        union(){
            linear_extrude(0.6) offset(-0.6) rrect(LCD_MARCO_W, LCD_MARCO_H, 5);
            translate([0,0,0.6-EPS]) linear_extrude(GROSOR-0.6) rrect(LCD_MARCO_W, LCD_MARCO_H, 5);
        }
        // orificio de la pantalla (recto, del tamaño de la pantalla + holgura)
        translate([0,0,-1]) linear_extrude(GROSOR+2) rrect(LCD_VENT_W, LCD_VENT_H, 0.8);
        // 4 agujeros para tornillo M3 de cabeza redonda
        for(x=[-1,1], y=[-1,1]) translate([x*LCD_AGUJ_X/2, y*LCD_AGUJ_Y/2, -1]) cylinder(d=AGUJ_D, h=GROSOR+2);
        // textos grabados en la cara vista (en espejo: se imprime boca abajo)
        translate([0,0,-EPS]) linear_extrude(0.6) mirror([1,0,0]) {
            translate([0,  LCD_VENT_H/2+7.6]) text("CÓDIGO ÓRBITA", size=4.6, halign="center", valign="center", font=FUENTE);
            translate([0, -(LCD_VENT_H/2+7.6)]) text("esero", size=4.6, halign="center", valign="center", font=FUENTE);
        }
    }
}

// ---------------------------------------------------------------------
//  2) MARCO DE LA RANURA DE LA TAPA (por donde asoma el shield)
//     Medidas de la parte del shield que asoma por la tapa: 57,5 × 10 mm
//     (sobresale 19 mm). Se añade 1 mm de holgura.
//     Lleva una faldilla que entra en el corte de la tapa: centra el marco
//     y da más superficie de pegado. Dos agujeros M3 opcionales.
// ---------------------------------------------------------------------
RAN_L   = 58.5;     // largo interior: shield de 57,5 mm + 1 mm de holgura
RAN_W   = 11.0;     // ancho interior: shield de 10 mm de grosor + 1 mm de holgura
ALA     = 9;        // ancho del ala del marco alrededor de la ranura
FALDA_T = 1.2;      // grosor de la faldilla
FALDA_H = 2.0;      // cuánto entra la faldilla en la tapa (≈ grosor de la tapa)
TORNILLOS = true;   // agujeros M3 en los extremos

module marco_ranura(){
    OUT_L = RAN_L + 2*ALA + (TORNILLOS ? 14 : 0);
    OUT_W = RAN_W + 2*ALA;
    difference(){
        union(){
            linear_extrude(0.6) offset(-0.6) rrect(OUT_L, OUT_W, 5);
            translate([0,0,0.6-EPS]) linear_extrude(GROSOR-0.6) rrect(OUT_L, OUT_W, 5);
            // faldilla que entra en el corte
            translate([0,0,GROSOR-EPS]) linear_extrude(FALDA_H) difference(){
                rrect(RAN_L+2*FALDA_T, RAN_W+2*FALDA_T, 1.2+FALDA_T);
                rrect(RAN_L, RAN_W, 1.2);
            }
        }
        // ranura con chaflán hacia la cara vista
        translate([0,0,-EPS]) hull(){
            linear_extrude(EPS) rrect(RAN_L+3, RAN_W+3, 2.7);
            translate([0,0,1.5]) linear_extrude(EPS) rrect(RAN_L, RAN_W, 1.2);
        }
        translate([0,0,-1]) linear_extrude(GROSOR+FALDA_H+2) rrect(RAN_L, RAN_W, 1.2);
        // textos grabados en la cara vista (en espejo: se imprime boca abajo)
        // nombre de la baliza a los dos lados de la ranura (siempre queda uno a la vista)
        translate([0,0,-EPS]) linear_extrude(0.6) mirror([1,0,0]) for(sy=[-1,1])
            translate([0, sy*(RAN_W/2+ALA/2)]) text(NOMBRES_MARCO[BALIZA], size=4.4, halign="center", valign="center", font=FUENTE);
        if (TORNILLOS) for(s=[-1,1]) translate([s*(RAN_L/2+ALA/2+5), 0, 0]){
            translate([0,0,-1]) cylinder(d=AGUJ_D, h=GROSOR+2);
            translate([0,0,-EPS]) cylinder(d1=AVELL_D, d2=AGUJ_D, h=(AVELL_D-AGUJ_D)/2);
        }
    }
}


// ---------------------------------------------------------------------
//  3) ARANDELA DECORATIVA DEL PULSADOR ARCADE
//     Va entre la tapa y el borde (pestaña) del pulsador: queda sujeta por
//     la tuerca del propio pulsador, sin pegamento.
//     PUL_D = agujero del pulsador: 24 mm (arcade pequeño) o 30 mm (estándar).
//     Si tu pulsador es de los que encajan a presión, comprueba que el grosor
//     de la tapa + PUL_T no supera lo que admiten sus pestañas (suele ser 3 mm o menos).
// ---------------------------------------------------------------------
PUL_D   = 30;       // agujero / cuerpo del pulsador (24 o 30)
PUL_ALA = 6;        // ancho visible del anillo
PUL_T   = 2.0;      // grosor del anillo

module anillo_pulsador(){
    difference(){
        union(){
            cylinder(d=PUL_D+2*PUL_ALA-1.2, h=0.6);
            translate([0,0,0.6-EPS]) cylinder(d=PUL_D+2*PUL_ALA, h=PUL_T-0.6);
        }
        translate([0,0,-1]) cylinder(d=PUL_D+0.4, h=PUL_T+2, $fn=96);
        // dos muescas finas grabadas, como marcas de un dial
        for(a=[0,180]) rotate(a) translate([PUL_D/2+PUL_ALA/2+0.2, 0, -EPS]) linear_extrude(0.5) square([PUL_ALA*0.6, 0.8], center=true);
    }
}
echo(str("PULSADOR: agujero en la tapa de ", PUL_D, " mm · diámetro exterior del anillo ", PUL_D+2*PUL_ALA, " mm"));


// ---------------------------------------------------------------------
//  4) PLACA IDENTIFICATIVA (lateral o frontal de la caja)
//     Se imprime boca arriba con el relieve hacia arriba: si cambias de
//     filamento al llegar a 2 mm de altura, letras y borde salen en otro color.
//     Fijación: 2 tornillos M3 o cinta de doble cara.
// ---------------------------------------------------------------------
PLACA_W = 70; PLACA_H = 34; PLACA_T = 2.0; RELIEVE = 0.8;
module placa(){
    difference(){
        linear_extrude(PLACA_T) rrect(PLACA_W, PLACA_H, 4);
        for(s=[-1,1]) translate([s*(PLACA_W/2-5), 0, -1]) cylinder(d=AGUJ_D, h=PLACA_T+2);
    }
    translate([0,0,PLACA_T-EPS]) linear_extrude(RELIEVE) {
        difference(){ rrect(PLACA_W-2, PLACA_H-2, 3.2); rrect(PLACA_W-3.6, PLACA_H-3.6, 2.4); }
        translate([-PLACA_W/2+17, 0]) text(LETRAS[BALIZA], size=17, halign="center", valign="center", font="DejaVu Sans:style=Bold");
        translate([9, 5]) text(NOMBRES[BALIZA], size=6, halign="center", valign="center", font=FUENTE);
        translate([9, -5]) text("RADIOBALIZA", size=3.4, halign="center", valign="center", font=FUENTE);
    }
}

// ---------------------------------------------------------------------
//  5) BANDEJA: todas las piezas de una baliza para imprimir de una vez
//     (en Bambu Studio: clic derecho → «Dividir» → «En objetos»)
// ---------------------------------------------------------------------
module bandeja(){
    translate([0, 42, 0])   marco_lcd();
    translate([0, -10, 0])  marco_ranura();
    translate([-30, -55, 0]) anillo_pulsador();
    translate([35, -55, 0])  placa();
}

// Medida del corte que hay que hacer en la tapa (se muestra en la consola)
echo(str("CORTE EN LA TAPA para la ranura: ", RAN_L+2*FALDA_T+0.4, " x ", RAN_W+2*FALDA_T+0.4, " mm"));
echo(str("CORTE EN LA PARED para la LCD: ", LCD_VENT_W, " x ", LCD_VENT_H, " mm (agujeros de 3,3 mm a ", LCD_AGUJ_X, " x ", LCD_AGUJ_Y, " mm)"));

if (PARTE=="bandeja") bandeja();
else if (PARTE=="lcd") marco_lcd();
else if (PARTE=="pulsador") anillo_pulsador();
else if (PARTE=="placa") placa();
else marco_ranura();
