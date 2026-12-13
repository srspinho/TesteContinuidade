// =====================================================================
//  Caixa COMPACTA do Testador de Continuidade — Versão 1 (transistor)
//  - placa perfurada pequena (10 × 9 furos), buzzer e LED presos na tampa
//  - suporte de pilhas em pé junto à parede de trás
//  - pontas de prova com fio fixo, saindo pela lateral direita
//  Parâmetros em mm. Renderize com:  parte = "base" | "tampa" | "montagem" | "explodida"
// =====================================================================
parte = "montagem";
$fn = 64;

// ---------- caixa ----------
int_x = 55;     // largura interna
int_y = 48;     // profundidade interna
int_z = 29.5;   // altura interna (VU de 27 mm + folga)
parede = 2.2;
fundo  = 2.0;
tampa_esp = 2.5;

// parafusos: torres externas nos cantos ("orelhas"), fora do espaço interno
torre_d = 6.4;  torre_desloc = 2.4;  furo_guia = 2.6;  furo_tampa = 3.4;  cabeca_d = 6.2;
cantos = [[-torre_desloc, -torre_desloc], [int_x + torre_desloc, -torre_desloc],
          [-torre_desloc, int_y + torre_desloc], [int_x + torre_desloc, int_y + torre_desloc]];

// ---------- VU-meter (todo por dentro; a moldura encosta nas paredes da frente e da esquerda) ----------
vu_mold_x = 26.5;  vu_mold_y = 30.5;  vu_mold_z = 10;   // moldura (CONFIRA)
vu_janela_d = 22;  vu_janela_desloc = [0, 0];
vu_corpo_d = 18.5; vu_prof = 27;
vu_centro = [vu_mold_x/2 + 0.3, vu_mold_y/2 + 0.3];     // centro da moldura
vu_guia_h = 4;

// ---------- itens da tampa ----------
sw_pos = [36, 11.5];  sw_x = 12.5;  sw_y = 19;  sw_painel = 1.5;
led_pos = [48, 8];    led_d = 7.8;
bz_pos  = [48.5, 24.5]; bz_d = 12;  bz_h = 9.5;     // buzzer colado por baixo da tampa
cal_pos = [48, 15];   // acesso ao trimpot RV1

// ---------- placa perfurada compacta (10 × 9 furos) ----------
pcb_col = 10; pcb_lin = 9;
pcb_x = pcb_col*2.54;  pcb_y = pcb_lin*2.54;  pcb_esp = 1.6;
pcb_pos = [cal_pos[0] - 1.27 - 2.54*7, cal_pos[1] - (pcb_y - 1.27 - 2.54*3)];   // RV1 (H4) embaixo do furo CAL
pcb_fita = 1.5;    // fita dupla-face espessa

// ---------- suporte de 2 pilhas AAA, em pé ----------
bat_x = 52;  bat_y = 15;  bat_z = 26;   // (comprimento × espessura × altura) — CONFIRA
bat_pos = [(int_x - bat_x)/2, int_y - bat_y - 0.5];

// ---------- saída dos fios das pontas (parede direita) ----------
fio_d = 4.5;  fio_y = [17, 10];  fio_z = 15;   // [ponta +, ponta −]

// =====================================================================
module rrect(x, y, h, r) { translate([r, r, 0]) linear_extrude(h) offset(r) square([x-2*r, y-2*r]); }
module texto(t, s=5, al="center") { text(t, size=s, font="Liberation Sans:style=Bold", halign=al, valign="center"); }

// contorno externo: retângulo arredondado que passa pelas torres dos parafusos dos cantos
module contorno2d() { hull() for (c = cantos) translate(c) circle(d = torre_d); }

// ------------------------- BASE -------------------------
module base() {
    difference() {
        linear_extrude(fundo + int_z) contorno2d();
        // espaço interno
        translate([0, 0, fundo]) cube([int_x, int_y, int_z + 1]);
        // furos guia dos parafusos
        for (c = cantos) translate([c[0], c[1], fundo + int_z - 14]) cylinder(d = furo_guia, h = 15);
        // saída dos fios das pontas (parede direita) + marcações
        for (y = fio_y) translate([int_x - 1, y, fundo + fio_z]) rotate([0, 90, 0]) cylinder(d = fio_d, h = 10);
        for (i = [0:1]) translate([int_x + torre_desloc + torre_d/2 - 0.5, fio_y[i], fundo + fio_z + 6.5]) rotate([90, 0, 90])
            linear_extrude(1) texto(i == 0 ? "+" : "−", 5);
        // nome no fundo (por baixo)
        translate([int_x/2, int_y/2, -0.01]) mirror([1,0,0]) linear_extrude(0.6) texto("CONTINUIDADE", 5);
    }
    // guias do suporte de pilhas
    intersection() {
        translate([0, 0, fundo]) cube([int_x, int_y, 20]);
        translate([bat_pos[0], bat_pos[1], fundo]) for (c = [[0,0,0],[1,0,90],[1,1,180],[0,1,270]])
            translate([c[0]*bat_x, c[1]*bat_y, 0]) rotate(c[2])
                translate([-2, -2, 0]) difference() { cube([8, 8, 8]); translate([1.6, 1.6, -1]) cube([10, 10, 10]); }
    }
    // guias da placa
    intersection() {
        translate([0, 0, fundo]) cube([int_x, int_y, 20]);
        translate([pcb_pos[0], pcb_pos[1], fundo]) for (c = [[0,0,0],[1,0,90],[1,1,180],[0,1,270]])
            translate([c[0]*pcb_x, c[1]*pcb_y, 0]) rotate(c[2])
                translate([-1.9, -1.9, 0]) difference() { cube([6, 6, pcb_fita + pcb_esp + 1]); translate([1.6, 1.6, -1]) cube([10, 10, 10]); }
    }
}

// ------------------------- TAMPA -------------------------
// placa lisa: face de cima em z = tampa_esp; detalhes só por baixo (z < 0)
module tampa() {
    difference() {
        union() {
            linear_extrude(tampa_esp) contorno2d();
            // cantoneira traseira-direita da moldura do VU (frente e esquerda encostam nas paredes)
            translate([vu_mold_x + 0.6, vu_mold_y + 0.6, -vu_guia_h]) difference() {
                translate([-6, -6, 0]) cube([7.6, 7.6, vu_guia_h]);
                translate([-7, -7, -1]) cube([7, 7, vu_guia_h + 2]);
            }
        }
        for (c = cantos) translate([c[0], c[1], -1]) {
            cylinder(d = furo_tampa, h = tampa_esp + 2);
            translate([0, 0, 1 + tampa_esp - 1.6]) cylinder(d1 = furo_tampa, d2 = cabeca_d, h = 1.61);
        }
        translate([vu_centro[0] + vu_janela_desloc[0], vu_centro[1] + vu_janela_desloc[1], -1]) cylinder(d = vu_janela_d, h = tampa_esp + 2);
        translate([led_pos[0], led_pos[1], -1]) cylinder(d = led_d, h = tampa_esp + 2);
        translate([sw_pos[0], sw_pos[1], 0]) {
            translate([-sw_x/2, -sw_y/2, -5]) cube([sw_x, sw_y, 10]);
            translate([-sw_x/2 - 2, -sw_y/2 - 2, -5]) cube([sw_x + 4, sw_y + 4, 5 + tampa_esp - sw_painel]);
        }
        translate([cal_pos[0], cal_pos[1], -1]) cylinder(d = 3.5, h = tampa_esp + 2);
        // rebaixo de 0,6 mm p/ centralizar o buzzer colado por baixo
        translate([bz_pos[0], bz_pos[1], -1]) cylinder(d = bz_d + 0.6, h = 1.6);
        translate([bz_pos[0], bz_pos[1], -1]) {
            for (a = [0:60:359]) rotate(a) translate([3.6, 0, 0]) cylinder(d = 1.8, h = tampa_esp + 2);
            cylinder(d = 1.8, h = tampa_esp + 2);
        }
    }
}

// --------------------- peças de referência (só p/ visualização) ---------------------
function furo(c, l) = [pcb_pos[0] + 1.27 + 2.54*c, pcb_pos[1] + pcb_y - 1.27 - 2.54*l];
module fantasmas() {
    translate([0, 0, fundo + pcb_fita]) {
        color("darkgreen", 0.9) translate([pcb_pos[0], pcb_pos[1], 0]) cube([pcb_x, pcb_y, pcb_esp]);
        translate([0, 0, pcb_esp]) {
            color("royalblue") translate(furo(7, 3) - [3.5, 2.5]) cube([7, 5, 5]);
            color("#222") translate(furo(7, 6) - [3.8, 1.3]) cube([7.6, 2.6, 4.5]);
            for (r = [[3,1,7,1],[2,4,6,4],[3,5,7,5]]) color("tan")
                translate(furo(r[0], r[1]) + [2.54*1.15, 0, 1.3]) rotate([0, 90, 0]) cylinder(d = 2.3, h = 2.54*1.7 + 0.1);
            color("tan") translate(furo(7, 7.5) + [0, 0, 0]) cylinder(d = 2.3, h = 9);
        }
    }
    color("dimgray") translate([bat_pos[0], bat_pos[1], fundo]) cube([bat_x, bat_y, bat_z]);
    for (i = [0:1]) color(i == 0 ? "red" : "black")
        translate([int_x, fio_y[i], fundo + fio_z]) rotate([0, 90, 0]) cylinder(d = 3.5, h = 25);
}
module fantasmas_tampa() {
    translate([vu_centro[0], vu_centro[1], 0]) {
        color("lightcyan", 0.6) translate([-vu_mold_x/2, -vu_mold_y/2, -vu_mold_z]) cube([vu_mold_x, vu_mold_y, vu_mold_z]);
        color("white", 0.95) translate([vu_janela_desloc[0], vu_janela_desloc[1], -1]) cylinder(d = vu_janela_d - 0.4, h = 0.9);
        color("white", 0.9) translate([0, 0, -vu_prof]) cylinder(d = vu_corpo_d, h = vu_prof - vu_mold_z);
    }
    translate([sw_pos[0], sw_pos[1], tampa_esp]) {
        color("black") translate([-sw_x/2 - 1, -sw_y/2 - 1, 0]) cube([sw_x + 2, sw_y + 2, 2]);
        color("dodgerblue") translate([-sw_x/2 + 1, -sw_y/2 + 1, 2]) cube([sw_x - 2, sw_y - 2, 4]);
        color("black") translate([-sw_x/2, -sw_y/2, -20]) cube([sw_x, sw_y, 20]);
    }
    color("red") translate([led_pos[0], led_pos[1], -8]) cylinder(d = 7.6, h = 8 + tampa_esp + 3);
    color("black") translate([bz_pos[0], bz_pos[1], -bz_h]) cylinder(d = bz_d, h = bz_h);
}

if (parte == "base") base();
else if (parte == "tampa") translate([0, 0, tampa_esp]) rotate([180, 0, 0]) tampa();
else if (parte == "explodida") {
    color("teal") base(); fantasmas();
    translate([0, 0, fundo + int_z + 30]) { color("mediumaquamarine") tampa(); fantasmas_tampa(); }
} else {
    color("teal") base(); fantasmas();
    translate([0, 0, fundo + int_z]) { color("mediumaquamarine") tampa(); fantasmas_tampa(); }
}
