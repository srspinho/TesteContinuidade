// =====================================================================
//  Caixa do Testador de Continuidade — Versão 1 (transistor)
//  Parâmetros em mm. Renderize com:  parte = "base" | "tampa" | "montagem"
// =====================================================================
parte = "montagem";
$fn = 64;

// ---------- caixa ----------
int_x = 110;    // espaço interno (largura)
int_y = 70;     // espaço interno (profundidade)
int_z = 36;     // espaço interno (altura, do fundo até a tampa)
parede = 2.2;
fundo  = 2.0;
tampa_esp = 2.5;
raio = 6;       // raio dos cantos externos
folga = 0.3;    // folga de encaixe da tampa

// parafusos da tampa (M3 autoatarraxante ou parafuso 3 mm p/ plástico)
torre_d = 7.5;  furo_guia = 2.6;  furo_tampa = 3.4;  cabeca_d = 6.2;
torre_pos = [[3.75,3.75],[int_x-3.75,3.75],[3.75,int_y-3.75],[int_x-3.75,int_y-3.75]];

// ---------- VU-meter ----------
vu_pos = [30, 24];          // centro na tampa (coord. internas)
vu_corpo_d = 18.5;          // diâmetro do corpo traseiro (CONFIRA)
vu_mold_x = 26.5;           // moldura frontal: largura (CONFIRA)
vu_mold_y = 30.5;           // moldura frontal: altura  (CONFIRA)
vu_rebaixo = 1.0;           // rebaixo p/ assentar a moldura
vu_prof = 27;               // profundidade total do instrumento

// ---------- LED ----------
led_pos = [70, 14];  led_d = 7.8;

// ---------- chave gangorra ----------
sw_pos = [92, 14];  sw_x = 12.5;  sw_y = 19;   // recorte
sw_painel = 1.5;    // espessura da tampa na região da chave (p/ as travas)

// ---------- placa perfurada (18 × 16 furos = 16 × 14 úteis + margem) ----------
pcb_pos = [58, 21];  pcb_x = 45.72;  pcb_y = 40.64;  pcb_esp = 1.6;
pcb_altura = 5;      // altura dos pinos de apoio
pcb_furo = 2.5;      // furo guia p/ parafuso M2.5/M3 autoatarraxante

// posição de um furo da placa (col: A=0 … P=15, lin: 1..14 → 0..13)
function furo(col, lin) = [pcb_pos[0] + 1.27 + 2.54*(col+1),
                           pcb_pos[1] + pcb_y - (1.27 + 2.54*(lin+1))];
rv1_pos = furo(5, 10);     // cursor do trimpot RV1 (F11)
bz_pos  = furo(9, 2.5);    // centro do buzzer (J2–J5)

// ---------- suporte de pilhas 2× AAA ----------
bat_pos = [1.5, 36];  bat_x = 52;  bat_y = 26;  bat_z = 15;

// ---------- bornes / pontas de prova (parede frontal) ----------
borne_d = 6.2;      // furo p/ borne banana 4 mm (CONFIRA o seu)
borne_x = [15, 37]; // posições ao longo da largura
borne_z = 14;       // altura do centro, acima do fundo interno

// =====================================================================
ext_x = int_x + 2*parede;  ext_y = int_y + 2*parede;

module rrect(x, y, h, r) {
    translate([r, r, 0]) linear_extrude(h)
        offset(r) square([x-2*r, y-2*r]);
}

module texto(t, s=5, al="center") {
    text(t, size=s, font="Liberation Sans:style=Bold", halign=al, valign="center");
}

// ------------------------- BASE -------------------------
module base() {
    difference() {
        union() {
            difference() {
                rrect(ext_x, ext_y, fundo + int_z, raio);
                translate([parede, parede, fundo])
                    rrect(int_x, int_y, int_z + 1, max(raio - parede, 0.5));
            }
            // torres dos parafusos
            for (p = torre_pos) translate([parede + p[0], parede + p[1], 0]) {
                cylinder(d = torre_d, h = fundo + int_z);
            }
            // reforço das torres até as paredes
            for (p = torre_pos) translate([parede + p[0], parede + p[1], 0])
                linear_extrude(fundo + int_z)
                    translate([p[0] < int_x/2 ? -4 : 0, p[1] < int_y/2 ? -4 : 0]) square(4);
            // pinos de apoio da placa
            for (cx = [1.27+0*2.54, pcb_x-1.27], cy = [1.27, pcb_y-1.27])
                translate([parede + pcb_pos[0] + cx, parede + pcb_pos[1] + cy, 0])
                    cylinder(d = 5.5, h = fundo + pcb_altura);
            // guias do suporte de pilhas (cantos em L)
            translate([parede + bat_pos[0], parede + bat_pos[1], fundo])
                for (c = [[0,0,0],[1,0,90],[1,1,180],[0,1,270]])
                    translate([c[0]*bat_x, c[1]*bat_y, 0]) rotate(c[2])
                        translate([-1.6-0.4, -1.6-0.4, 0]) difference() {
                            cube([8, 8, 6]);
                            translate([1.6, 1.6, -1]) cube([10, 10, 8]);
                        }
        }
        // furos guia das torres
        for (p = torre_pos) translate([parede + p[0], parede + p[1], fundo + int_z - 14])
            cylinder(d = furo_guia, h = 15);
        // furos guia dos pinos da placa
        for (cx = [1.27, pcb_x-1.27], cy = [1.27, pcb_y-1.27])
            translate([parede + pcb_pos[0] + cx, parede + pcb_pos[1] + cy, fundo])
                cylinder(d = pcb_furo, h = pcb_altura + 1);
        // bornes na parede frontal
        for (bx = borne_x) translate([parede + bx, parede + 1, fundo + borne_z])
            rotate([90, 0, 0]) cylinder(d = borne_d, h = parede + 3);
        // marcações + e − acima dos bornes
        for (i = [0:1]) translate([parede + borne_x[i], 0.5, fundo + borne_z + 8.5])
            rotate([90, 0, 0]) linear_extrude(1) texto(i == 0 ? "+" : "−", 6);
        // nome no fundo (por baixo)
        translate([ext_x/2, ext_y/2, -0.01]) mirror([1,0,0]) linear_extrude(0.6)
            texto("TESTADOR DE CONTINUIDADE v1", 5);
    }
}

// ------------------------- TAMPA -------------------------
// modelada com a face de cima em z = tampa_esp (imprimir de cabeça para baixo)
module tampa() {
    difference() {
        union() {
            rrect(ext_x, ext_y, tampa_esp, raio);
            // aba de encaixe por dentro das paredes
            difference() {
                translate([parede + folga, parede + folga, -3])
                    rrect(int_x - 2*folga, int_y - 2*folga, 3, max(raio - parede - folga, 0.5));
                translate([parede + folga + 1.4, parede + folga + 1.4, -4])
                    rrect(int_x - 2*folga - 2.8, int_y - 2*folga - 2.8, 5, max(raio - parede - folga - 1.4, 0.5));
                for (p = torre_pos) translate([parede + p[0], parede + p[1], -4])
                    cylinder(d = torre_d + 1, h = 5);
            }
        }
        // furos dos parafusos com rebaixo p/ cabeça
        for (p = torre_pos) translate([parede + p[0], parede + p[1], -1]) {
            cylinder(d = furo_tampa, h = tampa_esp + 2);
            translate([0, 0, 1 + tampa_esp - 1.6]) cylinder(d1 = furo_tampa, d2 = cabeca_d, h = 1.61);
        }
        // VU-meter: furo do corpo + rebaixo da moldura + friso decorativo
        translate([parede + vu_pos[0], parede + vu_pos[1], 0]) {
            translate([0, 0, -5]) cylinder(d = vu_corpo_d, h = tampa_esp + 10);
            translate([-vu_mold_x/2, -vu_mold_y/2, tampa_esp - vu_rebaixo]) cube([vu_mold_x, vu_mold_y, 2]);
            translate([0, 0, tampa_esp - 0.6]) linear_extrude(1) difference() {
                offset(r = 3.2) square([vu_mold_x, vu_mold_y], center = true);
                offset(r = 2.2) square([vu_mold_x, vu_mold_y], center = true);
            }
        }
        // LED
        translate([parede + led_pos[0], parede + led_pos[1], -5]) cylinder(d = led_d, h = 10);
        // chave gangorra + afinamento por baixo p/ as travas
        translate([parede + sw_pos[0], parede + sw_pos[1], 0]) {
            translate([-sw_x/2, -sw_y/2, -5]) cube([sw_x, sw_y, 10]);
            translate([-sw_x/2 - 3, -sw_y/2 - 3, -5]) cube([sw_x + 6, sw_y + 6, 5 + tampa_esp - sw_painel]);
        }
        // acesso ao trimpot RV1 (calibração do VU)
        translate([parede + rv1_pos[0], parede + rv1_pos[1], -5]) cylinder(d = 3.5, h = 10);
        // furos de som sobre o buzzer
        translate([parede + bz_pos[0], parede + bz_pos[1], -5])
            for (a = [0:60:359]) rotate(a) translate([4.2, 0, 0]) cylinder(d = 2, h = 10);
        translate([parede + bz_pos[0], parede + bz_pos[1], -5]) cylinder(d = 2, h = 10);
        // textos gravados na face de cima
        translate([0, 0, tampa_esp - 0.6]) linear_extrude(1) {
            translate([parede + 33, parede + 56]) texto("CONTINUIDADE", 5.5);
            translate([parede + led_pos[0], parede + led_pos[1] - 8]) texto("LED", 3.5);
            translate([parede + sw_pos[0], parede + sw_pos[1] + 14]) texto("LIGA", 3.5);
            translate([parede + rv1_pos[0] - 3.5, parede + rv1_pos[1]]) texto("CAL VU ", 3, "right");
        }
    }
}

// --------------------- peças de referência (só p/ visualização) ---------------------
module fantasmas() {
    // placa
    color("darkgreen", 0.8) translate([parede + pcb_pos[0], parede + pcb_pos[1], fundo + pcb_altura])
        cube([pcb_x, pcb_y, pcb_esp]);
    color("black") translate([parede + bz_pos[0], parede + bz_pos[1], fundo + pcb_altura + pcb_esp])
        cylinder(d = 12, h = 9.5);
    color("royalblue") translate([parede + rv1_pos[0] - 3.5, parede + rv1_pos[1] - 2.5, fundo + pcb_altura + pcb_esp])
        cube([7, 5, 5]);
    // suporte de pilhas
    color("dimgray") translate([parede + bat_pos[0], parede + bat_pos[1], fundo]) cube([bat_x, bat_y, bat_z]);
    // bornes
    for (i = [0:1]) color(i == 0 ? "red" : "black")
        translate([parede + borne_x[i], 0, fundo + borne_z]) rotate([90, 0, 0]) cylinder(d = 9, h = 8);
}
// peças presas na tampa (z = 0 é a face de baixo da tampa)
module fantasmas_tampa() {
    // VU-meter
    translate([parede + vu_pos[0], parede + vu_pos[1], tampa_esp - vu_rebaixo]) {
        color("white", 0.9) translate([0, 0, -(vu_prof - 10)]) cylinder(d = vu_corpo_d - 0.5, h = vu_prof - 10);
        color("lightcyan", 0.6) translate([-vu_mold_x/2 + 0.2, -vu_mold_y/2 + 0.2, 0]) cube([vu_mold_x - 0.4, vu_mold_y - 0.4, 10]);
    }
    // chave
    translate([parede + sw_pos[0], parede + sw_pos[1], tampa_esp]) {
        color("black") translate([-sw_x/2 - 1, -sw_y/2 - 1, 0]) cube([sw_x + 2, sw_y + 2, 2]);
        color("dodgerblue") translate([-sw_x/2 + 1, -sw_y/2 + 1, 2]) cube([sw_x - 2, sw_y - 2, 4]);
        color("black") translate([-sw_x/2, -sw_y/2, -18]) cube([sw_x, sw_y, 18]);
    }
    // LED
    color("red") translate([parede + led_pos[0], parede + led_pos[1], tampa_esp]) cylinder(d = 7.6, h = 4);
}

if (parte == "base") base();
else if (parte == "tampa") translate([0, 0, tampa_esp]) rotate([180, 0, 0]) tampa();     // face de cima na mesa
else if (parte == "explodida") {
    color("teal") base();
    translate([0, 0, fundo + int_z + 30]) { color("mediumaquamarine") tampa(); fantasmas_tampa(); }
    fantasmas();
} else {
    color("teal") base();
    translate([0, 0, fundo + int_z]) { color("mediumaquamarine") tampa(); fantasmas_tampa(); }
    fantasmas();
}
