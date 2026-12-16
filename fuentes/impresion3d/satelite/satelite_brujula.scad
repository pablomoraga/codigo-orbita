// =====================================================================
//  CÓDIGO ÓRBITA · Carcasa «Mini satélite» para la brújula (rastreador)
//  micro:bit V2 + portapilas 2×AAA · Club Robótica Granada
//
//  PIEZAS (cambia PARTE y exporta cada una a STL):
//    "cuerpo"  → frontal + paredes + paneles solares (asas) + antena
//    "tapa"    → tapa trasera con cuna para el portapilas
//    "prueba"  → plantilla fina para comprobar agujeros (imprime en ~10 min)
//    "montaje" → vista previa del conjunto (no imprimir)
//
//  Impresión: sin soportes. «cuerpo» y «tapa» se imprimen con la cara
//  exterior apoyada en la cama (tal y como salen en el STL).
//  Tornillería: 4 tornillos M3 × 10 mm (rosca chapa o autorroscantes).
// =====================================================================

PARTE  = "cuerpo";     // "cuerpo" | "tapa" | "prueba" | "montaje"

/* ---------- micro:bit V2 ---------- */
MB_W = 51.6;  MB_H = 42.0;  MB_T = 1.6;   // placa
MB_FRONT = 4.6;        // lo más alto por delante: botones (4,55 mm)
MB_BACK  = 5.5;        // lo más alto por detrás: conector JST (5,5 mm)
// Posición de la placa dentro de la carcasa (vista frontal): centro de la placa
MB_CY = -2;            // bajada 2 mm: deja 8 mm arriba para la clavija de la batería
// Posiciones medidas en la cara frontal (fotos de la placa montada, ±0,4 mm).
// Todas desde el CENTRO DE LA MATRIZ de LED, que está centrada en horizontal
// y 1,1 mm por debajo del centro de la placa (≈20 mm desde el borde de los pines).
LED_DY  = -1.1;        // centro de la matriz respecto al centro de la placa
LED_P   = 3.85;        // separación entre LED
LED_WIN = 19.6;        // ventana cuadrada de la matriz
BTN_X   = 20.2;        // botones A y B: misma altura que el centro de la matriz
// Pulsadores de la micro:bit V2: Diptronics DTSJ-61K (6,2 × 6,2 mm, cuerpo 3,5 mm,
// altura total 4,3 mm, recorrido 0,25 mm). Se accionan con 2 botones impresos.
SW_BODY_H = 3.5;  SW_H = 4.3;
BTN_A   = 7.8;         // hueco CUADRADO del botón A: deja pasar el cuerpo del pulsador (6,2 mm)
BTN_B   = 10.8;        // hueco REDONDO del botón B: deja pasar el cuerpo (diagonal 8,8 mm)
POCK_A  = 8.4;         // alojamiento interior A (cuadrado)
POCK_B  = 9.6;         // alojamiento interior B (redondo)
BTN_POCKET = 1.8;      // profundidad del alojamiento: deja 1,2 mm de frontal
CAP_GAP = 0.1;         // juego del botón impreso
CAP_OUT = 1.3;         // lo que sobresale el botón impreso del frontal
CAP_FL  = 0.6;         // grosor de la pestaña que impide que se salga
LOGO_DY = 13.2; LOGO_W = 10.6; LOGO_H = 7.0;   // logo táctil (8,2 × 4,8 mm)
MIC_X = 7.7;  MIC_DY = 11.3;  MIC_D = 3.0;     // LED del micrófono
LED_CY = MB_CY + LED_DY;   // centro de la matriz en la carcasa
// tetones de la tapa, los 3 unidos a las paredes de la cuna del portapilas
POSTS = [[-16.5, -16.0], [16.5, -16.0], [12.8, 15.9]];   // sin invadir el hueco de la pila (±13,4)
PK_G = 0.5;   PK_T = 1.6;   // marco de la placa: holgura por lado y grosor
PK_BOT = 0.3;                // holgura extra abajo (borde de los pines): 0,8 mm en total
KEY_W = 3.6;                 // llave de posición de la tapa
ESERO_S = 11;  ESERO_Y = -21.2;   // «esero» grande en minúscula bajo la pantalla

/* ---------- tapa: logo y título ---------- */
include <logo_crg.scad>          // logo trazado (56 × 31,3 mm)
LOGO_TAPA_Y = 5;                 // centro del logo
INCR_H = 0.4;                    // profundidad del grabado del logo/título (2 capas de 0,2)
module tapa_grafico2d(){ mirror([1,0,0]) {
    translate([0,LOGO_TAPA_Y]) logo_crg();
    translate([0,TITULO_Y]) text("CÓDIGO ÓRBITA", size=TITULO_S, halign="center", valign="center", font="Liberation Sans:style=Bold");
} }
// pieza del logo y título (mismo origen que la tapa) para imprimir en otro color
module tapa_logo(){ linear_extrude(INCR_H) tapa_grafico2d(); }
TITULO_Y = -17;  TITULO_S = 5;   // «CÓDIGO ÓRBITA» (antes 3,6)

/* ---------- portapilas 2×AAA (mide el tuyo) ---------- */
PACK_L = 53;  PACK_W = 26;  PACK_H = 16;

/* ---------- carcasa ---------- */
HOLG    = 0.4;    // holgura general
FRONT_T = 3.0;    // grosor del frontal
WALL    = 2.4;    // grosor de pared
TAPA_T  = 2.4;    // grosor de la tapa
LEDGE   = 0.5;    // separación frontal-placa: los pulsadores sobresalen 0,8 mm del frontal
IN_W = 66;  IN_H = 54;                     // hueco interior
IN_D = LEDGE + MB_T + MB_BACK + 0.5 + PACK_H + 0.6;   // profundidad interior
OUT_W = IN_W + 2*WALL;  OUT_H = IN_H + 2*WALL;
R_BODY = 7;
BOSS = [[-30,-24],[30,-24],[-30,24],[30,24]];   // tornillos de la tapa

/* ---------- antena (plato inclinado) ---------- */
ANT_T    = 3;      // grosor de la antena
ANT_R    = 32;     // radio exterior del plato → ancho ≈ de botón A a botón B
ANT_TILT = 22;     // inclinación del plato (grados)

/* ---------- ranuras laterales ---------- */
SLOT_W = 3.2;  SLOT_Z0 = 10;  SLOT_Z1 = 23;  SLOT_PASO = 5.5;

/* ---------- paneles solares (2 segmentos por lado) ---------- */
WING_T  = 3;      // grosor de paneles y brazos
SEG_W   = 19;  SEG_H = 34;  SEG_GAP = 3;   // cada segmento de panel
ARM_L   = 8;   ARM_W = 14;                 // brazo (viga) que une el panel al cuerpo
EYE_D   = 4.5;                             // orificio para el cordón (lateral derecho)

$fn = 64;
EPS = 0.01;

// ------------------------------------------------------------------
module rrect(w,h,r){ offset(r) square([w-2*r,h-2*r],center=true); }

// Extrusión con bordes suavizados (chaflán escalonado arriba y abajo)
module soft_extrude(h, c=0.8){
    n = 4;
    for(i=[0:n-1]){
        k = c*(n-i)/n;                       // cuánto se retira el borde en este escalón
        translate([0,0,i*c/n])       linear_extrude(c/n+EPS) offset(-k) children();
        translate([0,0,h-(i+1)*c/n]) linear_extrude(c/n+EPS) offset(-k) children();
    }
    translate([0,0,c]) linear_extrude(h-2*c) children();
}

// x donde empieza el primer segmento (lado derecho)
function seg_x(i) = OUT_W/2 + ARM_L + SEG_W/2 + i*(SEG_W+SEG_GAP);
WING_END = OUT_W/2 + ARM_L + 2*SEG_W + SEG_GAP;

module wing_side2d(eyelet=false){
    // viga central que recorre todo el panel
    translate([OUT_W/2-6, -ARM_W/2]) square([WING_END-(OUT_W/2-6), ARM_W]);
    // dos segmentos de panel
    for(i=[0,1]) translate([seg_x(i),0]) rrect(SEG_W, SEG_H, 2.5);
    // remate exterior (con orificio para el cordón en el lado derecho)
    translate([WING_END+3.5,0]) difference(){
        rrect(9, eyelet ? 13 : 9, 3);
        if(eyelet) circle(d=EYE_D);
    }
}
module silhouette_wings(){
    wing_side2d(eyelet=true);
    mirror([1,0]) wing_side2d(eyelet=false);
}

module antenna2d(){
    base = OUT_H/2;
    // mástil trapezoidal, ancho y corto, con agujero para el cordón
    difference(){
        polygon([[-14,base-4],[14,base-4],[10,base+13],[-10,base+13]]);
        translate([0,base+4]) rrect(10,4,1.9);   // ranura decorativa
    }
    // plato parabólico inclinado; pivota sobre su punto más bajo
    translate([0,base+8.5]) rotate(ANT_TILT) translate([0,ANT_R]) {
        offset(r=2.5) offset(r=-2.5) difference(){
            intersection(){ circle(r=ANT_R); translate([-ANT_R,-ANT_R]) square([2*ANT_R,14]); }
            translate([0,8]) circle(r=ANT_R-1.5);
        }
        // alimentador (brazo + receptor)
        translate([0,-ANT_R+15]) rrect(5,14,2.4);
        translate([0,-ANT_R+22]) circle(d=10);
    }
}

// Ranuras de las células solares (grabadas en la cara frontal)
module cells_side2d(){
    for(i=[0,1]) translate([seg_x(i),0]) {
        difference(){ rrect(SEG_W-3, SEG_H-3, 1.6); rrect(SEG_W-4.6, SEG_H-4.6, 0.8); }
        square([0.8, SEG_H-4], center=true);
        for(j=[-1:1]) translate([0, j*(SEG_H-3)/4]) square([SEG_W-4, 0.8], center=true);
    }
    // líneas de la viga
    for(j=[-1,1]) translate([OUT_W/2+ARM_L/2-1, j*3.5]) square([ARM_L+2, 0.7], center=true);
}
module cells2d(){ cells_side2d(); mirror([1,0]) cells_side2d(); }

// Ranura vertical que atraviesa una pared (extremos redondeados, imprime sin soportes)
module slot_x(){
    hull() for(z=[SLOT_Z0+SLOT_W/2, SLOT_Z1-SLOT_W/2])
        translate([0,0,z]) rotate([0,90,0]) cylinder(d=SLOT_W, h=WALL*4, center=true, $fn=24);
}

// Huecos que atraviesan el frontal
module front_holes2d(){
    translate([0,LED_CY]) rrect(LED_WIN, LED_WIN, 2);                 // matriz
    translate([-BTN_X,LED_CY]) rrect(BTN_A, BTN_A, 0.6);              // A: cuadrado
    translate([ BTN_X,LED_CY]) circle(d=BTN_B);                       // B: redondo
    translate([0,LED_CY+LOGO_DY]) rrect(LOGO_W, LOGO_H, LOGO_H/2-0.01); // logo
    translate([MIC_X,LED_CY+MIC_DY]) circle(d=MIC_D);                 // LED micrófono
}
// Alojamientos por dentro para el cuerpo de los pulsadores (6 × 6 mm)
module btn_pockets2d(){
    translate([-BTN_X,LED_CY]) rrect(POCK_A, POCK_A, 0.8);
    translate([ BTN_X,LED_CY]) circle(d=POCK_B);
}

module cara2d(){
    translate([0,LED_CY]) rrect(LED_WIN, LED_WIN, 2);
    translate([0,LED_CY+LOGO_DY]) rrect(LOGO_W, LOGO_H, LOGO_H/2-0.01);
    translate([MIC_X,LED_CY+MIC_DY]) circle(d=MIC_D+1);
}
// Marco decorativo alrededor de la pantalla (grabado)
module visor2d(){
    // contorno único que rodea pantalla y logo (como la «cara» de la micro:bit)
    difference(){
        offset(r=3.0) cara2d();
        offset(r=2.2) cara2d();
    }
}

// Etiquetas A y B y palabra «esero» grabadas
module ab_labels(){
    for(p=[[-1,"A"],[1,"B"]]) translate([p[0]*BTN_X, LED_CY+BTN_B/2+3.6])
        text(p[1], size=4.2, halign="center", valign="center", font="Poppins:style=Medium");
    translate([0, ESERO_Y]) text("esero", size=ESERO_S, halign="center", valign="center", font="Poppins:style=Medium");
}

// ------------------------------------------------------------------
//  ASIENTO DE LA MICRO:BIT
//  - marco alrededor de la placa (holgura 0,5 mm por lado)
//  - 3 nervios de presión en cada lateral del marco: la placa entra a presión
//    y se queda sujeta por rozamiento (sin pestañas que se rompan)
//  - la placa apoya por delante en una pestaña fina a lo largo de los
//    laterales del marco (sin topes cuadrados)
// ------------------------------------------------------------------
LIP_IN   = 0.8;    // lo que la pestaña de apoyo entra bajo el borde de la placa
module asiento_placa(){
    zb = FRONT_T + LEDGE + MB_T;
    // marco que rodea la placa: holgura 0,5 mm por lado y 1,2 mm abajo (borde de
    // los pines), con chaflán de entrada de 0,8 mm en todo el borde interior.
    // Hueco en cada lateral para el clic y libre arriba a la izquierda.
    hw = MB_W/2 + PK_G;
    y0 = MB_CY - MB_H/2 - PK_G - PK_BOT;   y1 = MB_CY + MB_H/2 + PK_G;
    hz = zb - FRONT_T;
    translate([0,0,FRONT_T-EPS]) difference(){
        linear_extrude(hz) translate([0,(y0+y1)/2]) rrect(2*hw+2*PK_T, y1-y0+2*PK_T, 1.2);
        translate([-hw, y0, -1]) cube([2*hw, y1-y0, hz+2]);
        // chaflán de entrada
        hull(){
            translate([-hw, y0, hz-0.8]) cube([2*hw, y1-y0, 0.01]);
            translate([-hw-0.8, y0-0.8, hz]) cube([2*hw+1.6, y1-y0+1.6, 1]);
        }
        // clavija de la batería, botón reset y USB
        translate([-MB_W/2-3, MB_CY+MB_H/2-1, -1]) cube([MB_W/2+3+7, 6, hz+2]);
    }
    // pestaña de apoyo por delante, en los laterales (fuera de la zona de los clics)
    for(sx=[-1,1])
        translate([sx>0 ? MB_W/2-LIP_IN : -(MB_W/2+PK_G+0.1), MB_CY-(MB_H/2-1), FRONT_T-EPS])
            cube([LIP_IN+PK_G+0.1, MB_H-2, LEDGE]);
    // nervios de presión en los laterales del marco: sujetan la placa por
    // rozamiento (0,15 mm de apriete por lado), sin piezas que se doblen
    for(sx=[-1,1], yy=RIB_Y) translate([sx*hw, yy, FRONT_T-EPS]) nervio(sx);
}
RIB_I = 0.15;                  // apriete de cada nervio contra el canto de la placa
RIB_Y = [MB_CY-12, MB_CY, MB_CY+12];
module nervio(sx){
    r = PK_G + RIB_I;          // lo que sobresale de la pared del marco
    hz = LEDGE + MB_T;
    // media caña vertical, con la parte de arriba en rampa para que entre la placa
    hull(){
        translate([0,0,0]) scale([r/1.0,1,1]) cylinder(r=1.0, h=hz-0.6, $fn=32);
        translate([0,0,hz-0.01]) scale([0.15/1.0,1,1]) cylinder(r=1.0, h=0.01, $fn=32);
    }
}

// ------------------------------------------------------------------
//  CUERPO (en coordenadas de vista frontal; luego se refleja para imprimir boca abajo)
// ------------------------------------------------------------------
module cuerpo_frontview(){
    difference(){
        union(){
            // frontal + paredes del cuerpo
            soft_extrude(FRONT_T + IN_D, 1.0) rrect(OUT_W, OUT_H, R_BODY);
            // paneles, brazos y antena
            soft_extrude(WING_T, 0.5) silhouette_wings();
            soft_extrude(ANT_T, 0.5) antenna2d();
        }
        // hueco interior
        translate([0,0,FRONT_T]) linear_extrude(IN_D+1) rrect(IN_W, IN_H, R_BODY-WALL);
        // agujeros del frontal + alojamientos de los pulsadores
        translate([0,0,-1]) linear_extrude(FRONT_T+2) front_holes2d();
        // muesca de posición de la tapa (pared superior)
        translate([0, IN_H/2+0.5, FRONT_T+IN_D-2.6]) linear_extrude(3) square([KEY_W+0.8, 2], center=true);
        // ranuras en los costados (menos plástico y paso libre a la radio)
        for(sx=[-1,1]) for(i=[-3:3]) translate([sx*OUT_W/2, i*SLOT_PASO, 0]) slot_x();
        for(sy=[-1,1]) for(i=[-4:4]) translate([i*SLOT_PASO, sy*OUT_H/2, 0]) rotate([0,0,90]) slot_x();
        // grabados (0,8 mm) en la cara frontal
        translate([0,0,-EPS]) linear_extrude(0.8) union(){ cells2d(); visor2d(); ab_labels(); }
    }
    asiento_placa();
    // columnas para los tornillos de la tapa
    for(b=BOSS) translate([b[0],b[1],FRONT_T-EPS]) difference(){
        cylinder(d=7.5, h=IN_D);
        translate([0,0,IN_D-12]) cylinder(d=2.6, h=13);
    }
}
module cuerpo(){ mirror([1,0,0]) cuerpo_frontview(); }

// ------------------------------------------------------------------
//  TAPA (cara exterior en la cama)
// ------------------------------------------------------------------
module tapa(){
    difference(){
        union(){
            soft_extrude(TAPA_T, 0.8) rrect(OUT_W, OUT_H, R_BODY);
            // reborde que encaja dentro del cuerpo
            //  (recortado alrededor de las 4 columnas de tornillo para que no apoye en ellas)
            translate([0,0,TAPA_T-EPS]) linear_extrude(2) difference(){
                rrect(IN_W-2*HOLG, IN_H-2*HOLG, R_BODY-WALL);
                rrect(IN_W-2*HOLG-3, IN_H-2*HOLG-3, R_BODY-WALL-1);
                for(b=BOSS) translate(b) circle(d=7.5+2*HOLG);
            }
            // llave: solo encaja con la antena arriba
            translate([0, IN_H/2+0.6-1.3, TAPA_T-EPS]) linear_extrude(2) square([KEY_W, 2.6], center=true);
        }
        // tornillos (avellanados por fuera)
        for(b=BOSS) translate([b[0],b[1],-1]) { cylinder(d=3.4,h=TAPA_T+4); cylinder(d1=7,d2=3.4,h=2.8); }
        // logo del Club Robótica Granada y título, grabados 0,6 mm (se leen por detrás).
        // Misma tapa para todos los equipos.
        translate([0,0,-EPS]) linear_extrude(INCR_H+EPS) tapa_grafico2d();
    }
    // cuna del portapilas: dos paredes con pestañas de presión
    cw = PACK_W + 2*HOLG;  ch = PACK_H*0.75;
    for(s=[-1,1]) translate([0, s*(cw/2+0.8), TAPA_T-EPS]) {
        translate([-PACK_L*0.35, -0.8, 0]) cube([PACK_L*0.7, 1.6, ch]);
        // pestaña con chaflán (imprime sin soportes)
        translate([-PACK_L*0.15, 0, ch-1.6]) rotate([0,90,0]) linear_extrude(PACK_L*0.3)
            polygon(s>0 ? [[0,-0.8],[1.6,-0.8],[0,-1.8]] : [[0,0.8],[1.6,0.8],[0,1.8]]);
    }
    // topes en los extremos (con hueco central para el cable)
    for(s=[-1,1]) translate([s*(PACK_L/2+HOLG+0.8), 0, TAPA_T-EPS]) difference(){
        translate([0,0,2.5]) cube([1.6, PACK_W*0.8, 5], center=true);
        cube([3, 8, 20], center=true);
    }
    // 3 tetones que tocan la micro:bit por detrás (no se mueve hacia la tapa),
    // todos pegados a la cuna: tira de pines (2) y etiqueta QR (1)
    post = IN_D - (LEDGE + MB_T) + 0.1;   // 0,1 mm de apriete: tocan la placa sin levantar la tapa
    for(p=POSTS) translate([p[0], p[1], TAPA_T-EPS]) cylinder(d=4.6, h=post);
}

// ------------------------------------------------------------------
//  PLANTILLA DE PRUEBA: solo el frontal fino, para comprobar
//  ventana, botones y logo con la micro:bit antes de imprimir todo
// ------------------------------------------------------------------
module prueba(){
    // frontal real (3 mm, con alojamientos) recortado a la zona de la placa + marco de la placa
    mirror([1,0,0]) {
        difference(){
            translate([0,MB_CY+1]) linear_extrude(FRONT_T) rrect(MB_W+8, MB_H+12, 4);
            translate([0,0,-1]) linear_extrude(FRONT_T+2) front_holes2d();
        }
        asiento_placa();
    }
}

// ------------------------------------------------------------------
// ------------------------------------------------------------------
//  BOTONES IMPRESOS A (cuadrado) y B (redondo)
//  Se meten por dentro antes de colocar la micro:bit. Apoyan en el pulsador
//  y la pestaña inferior impide que se salgan por delante.
// ------------------------------------------------------------------
STEM_H = CAP_GAP + (FRONT_T - BTN_POCKET) + CAP_OUT;   // vástago sobre la pestaña
module boton(cuadrado){
    hole = cuadrado ? BTN_A : BTN_B;
    stem = hole - 0.5;
    linear_extrude(CAP_FL) if(cuadrado) rrect(POCK_A-0.8, POCK_A-0.8, 0.8); else circle(d=POCK_B-1.0);
    translate([0,0,CAP_FL-EPS]) hull(){
        linear_extrude(STEM_H-0.4) if(cuadrado) rrect(stem, stem, 0.6); else circle(d=stem);
        linear_extrude(STEM_H) if(cuadrado) rrect(stem-0.8, stem-0.8, 0.4); else circle(d=stem-0.8);
    }
}
module botones(){ translate([-7,0,0]) boton(true); translate([7,0,0]) boton(false); }

if (PARTE=="botones") botones();
else if (PARTE=="tapa_logo") tapa_logo();
else if (PARTE=="frontal") rotate([0,180,0]) cuerpo_frontview();
else if (PARTE=="cuerpo") cuerpo();
else if (PARTE=="tapa") tapa();
else if (PARTE=="prueba") prueba();
else {
    color("#3a7bd5") cuerpo();
    color("#dddddd") translate([0,0,FRONT_T+IN_D+TAPA_T+12]) rotate([0,180,0]) tapa();
}
