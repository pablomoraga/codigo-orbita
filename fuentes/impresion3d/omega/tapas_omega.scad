// ===================================================================
//  CÓDIGO ÓRBITA · Estación OMEGA · Tapas para la caja estanca
//  Caja HOOSENSE IP65, cara de 140 × 105 mm.
//  Dos piezas que se colocan sobre la cara de la caja:
//    1) tapa_lcd   : marco compacto de la LCD 1602 con «esero» debajo
//    2) tapa_bornas: 8 agujeros de 7,5 mm (4 arriba + 4 abajo)
//  Las dos se imprimen boca abajo (la cara vista sobre la cama):
//  los textos van grabados en espejo y se leen bien al darle la vuelta.
//  Sirven también de plantilla para marcar los taladros en la caja.
//
//  PARTE = "tapa_lcd" | "tapa_bornas" | "montaje" (vista de la caja)
// ===================================================================
PARTE = "montaje";

$fn = 64;
EPS = 0.01;
FUENTE  = "Liberation Sans:style=Bold";
FUENTE2 = "Poppins:style=Medium";
GROSOR  = 3;        // grosor de las tapas
GRABADO = 0.6;      // profundidad del grabado de los textos

module rrect(w, h, r){ offset(r) square([w-2*r, h-2*r], center=true); }
module placa(w, h, r){
    // canto con chaflán de 0,6 mm en la cara vista
    hull(){
        linear_extrude(EPS) offset(-0.6) rrect(w, h, r);
        translate([0,0,0.6]) linear_extrude(GROSOR-0.6) rrect(w, h, r);
    }
}

// ---------------- 1) TAPA DE LA LCD ----------------
LCD_AGUJ_X = 75;  LCD_AGUJ_Y = 31;     // agujeros del módulo LCD (medidos)
LCD_VENT_W = 72.4; LCD_VENT_H = 25.4;  // pantalla 72 × 25 + 0,2 por lado
AGUJ_D = 3.3;                          // tornillo M3 (cabeza redonda)
LCD_W = 84;  LCD_H = 42;               // tamaño de la tapa
LCD_OFF_Y = -1.5;                      // la tapa baja un poco para que quepa «esero»
module tapa_lcd(){
    difference(){
        translate([0,LCD_OFF_Y,0]) placa(LCD_W, LCD_H, 4);
        translate([0,0,-1]) linear_extrude(GROSOR+2) rrect(LCD_VENT_W, LCD_VENT_H, 0.8);
        for(x=[-1,1], y=[-1,1]) translate([x*LCD_AGUJ_X/2, y*LCD_AGUJ_Y/2, -1]) cylinder(d=AGUJ_D, h=GROSOR+2);
        translate([0,0,-EPS]) linear_extrude(GRABADO) mirror([1,0,0])
            translate([0, -LCD_VENT_H/2-5.6]) text("esero", size=7, halign="center", valign="center", font=FUENTE2);
    }
}

// ---------------- 2) TAPA DE LAS BORNAS ----------------
BOR_D   = 7.7;           // agujero de 7,5 mm + 0,2 de holgura de impresión
BOR_N   = 4;             // bornas por fila
BOR_PX  = 24;            // separación entre bornas de una fila
BOR_Y1  = 7;             // fila de arriba (panel MICRO:BIT)
BOR_Y2  = -11;            // fila de abajo  (panel PANTALLA)
BOR_W = 104;  BOR_H = 44;
TITULO  = "CÓDIGO ÓRBITA";
ESTILO  = "consola";      // "rectangulo" o "consola"

// contorno de la tapa
module bornas_contorno(){
    if (ESTILO=="consola")
        // consola de nave: esquinas achaflanadas y pestañas laterales
        offset(r=2) offset(delta=-2) union(){
            polygon([[-BOR_W/2+7,-BOR_H/2],[BOR_W/2-7,-BOR_H/2],[BOR_W/2,-BOR_H/2+7],
                     [BOR_W/2,BOR_H/2-7],[BOR_W/2-7,BOR_H/2],[-BOR_W/2+7,BOR_H/2],
                     [-BOR_W/2,BOR_H/2-7],[-BOR_W/2,-BOR_H/2+7]]);
        }
    else rrect(BOR_W, BOR_H, 4);
}
// decoración grabada (igual para todas las bornas: no da pistas)
module bornas_deco2d(){
    translate([0, BOR_Y1+10.2]) text(TITULO, size=4.2, halign="center", valign="center", font=FUENTE);
    if (ESTILO=="consola") {
        // aro alrededor de cada borna
        for(i=[0:BOR_N-1], y=[BOR_Y1, BOR_Y2]) translate([(i-(BOR_N-1)/2)*BOR_PX, y])
            difference(){ circle(d=BOR_D+7.4); circle(d=BOR_D+6.4); }
        // marco interior que sigue el contorno
        difference(){
            offset(delta=-2.6) bornas_contorno(); offset(delta=-3.3) bornas_contorno();
            translate([0, BOR_Y1+10.2]) square([44, 8], center=true);   // hueco para el título
        }
        // separación entre filas, con hueco central
        for(s=[-1,1]) translate([s*(BOR_W/4+3), (BOR_Y1+BOR_Y2)/2]) square([BOR_W/2-14, 0.6], center=true);
        // pequeña órbita con la EEI en el hueco central
        translate([0,(BOR_Y1+BOR_Y2)/2]) {
            difference(){ scale([1,0.38]) circle(d=9); scale([1,0.38]) circle(d=7.8); }
            translate([3.4,1.0]) circle(d=1.8);
        }
    }
}
module tapa_bornas(){
    difference(){
        hull(){
            linear_extrude(EPS) offset(-0.6) bornas_contorno();
            translate([0,0,0.6]) linear_extrude(GROSOR-0.6) bornas_contorno();
        }
        for(i=[0:BOR_N-1], y=[BOR_Y1, BOR_Y2])
            translate([(i-(BOR_N-1)/2)*BOR_PX, y, -1]) cylinder(d=BOR_D, h=GROSOR+2);
        translate([0,0,-EPS]) linear_extrude(GRABADO) mirror([1,0,0]) bornas_deco2d();
    }
}

// ---------------- vista de montaje sobre la caja ----------------
CAJA_W = 140;  CAJA_H = 105;            // cara de la caja (origen abajo a la izquierda)
POS_LCD    = [56, 31];                  // centro de la ventana LCD sobre la cara
POS_BORNAS = [70, 77];                  // centro de la tapa de bornas
module montaje(){
    color("lavender") difference(){
        translate([0,0,-2.5]) linear_extrude(2.5) translate([CAJA_W/2,CAJA_H/2]) rrect(CAJA_W, CAJA_H, 6);
        for(p=[[5,100],[135,100],[5,6],[136,6]]) translate([p[0],p[1],-5]) cylinder(d=4.5,h=10);
        // taladros que hay que hacer en la caja (mismas medidas que las tapas)
        translate([POS_LCD[0],POS_LCD[1],-5]) {
            linear_extrude(10) rrect(LCD_VENT_W, LCD_VENT_H, 0.8);
            for(x=[-1,1], y=[-1,1]) translate([x*LCD_AGUJ_X/2, y*LCD_AGUJ_Y/2, 0]) cylinder(d=AGUJ_D, h=10);
        }
        for(i=[0:BOR_N-1], y=[BOR_Y1, BOR_Y2]) translate([POS_BORNAS[0]+(i-(BOR_N-1)/2)*BOR_PX, POS_BORNAS[1]+y, -5]) cylinder(d=7.5, h=10);
    }
    color("silver") translate([103,7.5,0]) cube([25,18,0.3]);     // etiqueta HOOSENSE (aprox.)
    color("gold") translate([POS_LCD[0],POS_LCD[1],GROSOR]) mirror([0,0,1]) mirror([1,0,0]) tapa_lcd();
    color("gold") translate([POS_BORNAS[0],POS_BORNAS[1],GROSOR]) mirror([0,0,1]) mirror([1,0,0]) tapa_bornas();
}

if (PARTE=="tapa_lcd") tapa_lcd();
else if (PARTE=="tapa_bornas") tapa_bornas();
else montaje();
