// Insignia «Código Órbita» · llavero de dos colores
// Cambio de color en la capa de altura = base_h (pausa M600 o cambio de filamento en el laminador)
d       = 45;    // diámetro del disco (mm)
base_h  = 2.4;   // grosor de la base
relieve = 1.0;   // altura del relieve
$fn     = 96;

module iss2d() {                       // Silueta simplificada de la EEI
    square([24, 1.2], center = true);                        // armazón
    for (x = [-10.5, -7.5, 7.5, 10.5], y = [-4.6, 4.6])
        translate([x, y]) square([2.2, 7.4], center = true); // paneles solares
    square([2.6, 9], center = true);                         // módulos
    translate([0, -5.2]) square([5, 1.6], center = true);
}

module frente2d() {
    difference() { circle(d = d); circle(d = d - 3); }       // borde
    translate([0, 4]) circle(r = 7);                         // Tierra
    translate([0, 4]) rotate(15) difference() {              // órbita
        scale([16, 6]) circle(r = 1);
        scale([14.8, 4.8]) circle(r = 1);
    }
    translate([10.7, 10.7]) rotate(15) scale(0.4) iss2d();   // la EEI en su órbita
    translate([0, -11])   text("CÓDIGO", size = 4,   halign = "center", valign = "center",
                               font = "Liberation Sans:style=Bold");
    translate([0, -16.5]) text("ÓRBITA", size = 3.5, halign = "center", valign = "center",
                               font = "Liberation Sans:style=Bold");
}

difference() {
    union() {
        cylinder(d = d, h = base_h);
        translate([0, d/2 + 3, 0]) cylinder(d = 10, h = base_h);     // pestaña del llavero
        translate([0, 0, base_h]) linear_extrude(relieve) frente2d(); // relieve (2.º color)
    }
    translate([0, d/2 + 3, -1]) cylinder(d = 4.5, h = base_h + 2);  // agujero de la anilla
    // Texto grabado por detrás (en espejo para que se lea al darle la vuelta)
    translate([0, 0, -0.01]) linear_extrude(0.6) mirror([1, 0, 0])
        text("MISIÓN CUMPLIDA", size = 3.4, halign = "center", valign = "center",
             font = "Liberation Sans:style=Bold");
}
