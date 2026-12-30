// Držák Tang Nano 20K + Raspberry Pi Pico. Rozměry v mm.
// Desky leží součástkami nahoru ve výšce H nad základnou, dupont kabely visí pod nimi
// a k pinům je přístup ze stran. Desky drží plastové překlady na šroubech M3 × 10
// do zatavovacích matic ve sloupcích (stejné jako u krabičky v absolventské práci).
//
// Tang: zespodu ho nesou 4 malé opěrky v rozích (tam nejsou piny ani konektory),
//       shora ho drží překlad přes připájené piny č. 3 vedle FPGA a překlad přes HDMI.
// Pico: sedí na 4 sloupcích s kolíky v dírách, shora ho drží 2 stejné překlady.
//
// Osy: X podél desek (Tang: USB-C na X=0, HDMI vpravo), Y napříč, Z nahoru.
// Díl: sestava | zakladna | preklad_tang_cip | preklad_tang_hdmi | preklad_pico | zkouska
dil = "sestava";
$fn = 40;

// ---- obecné ----
H = 23;              // spodek desek nad základnou: lišta 2,5 + dupont 14 + ohyb drátu
zakl_t = 3;          // tloušťka základny
zakl_R = 4;
vule = 0.4;          // mezera mezi sloupkem a hranou desky (u hrany visí dupont)
sl = 9;              // šířka sloupků, jako u krabičky měřiče (kolem matice zbude 2,2 mm stěny)
// zatavovací matice M3: Olimex NUT-M3-SINK, vnější průměr 5, délka 6,5
vlozka = 4.6;        // průměr díry, vyzkoušeno tiskem u krabičky měřiče
vlozka_h = 8;        // hloubka díry (rezerva na vytlačený plast)
vlozka_vule = 0.5;   // vybrání zespodu překladu: matice nebo vytlačený plast smí o tolik vyčnívat
sroub_volna = 3.4;   // díra v překladu
hlava_d = 6.4;       // zahloubení pro hlavu šroubu
pod_hlavou = 3.5;    // kolik plastu zůstane pod hlavou: šroub M3 × 10 jde ~6 mm do matice
nosnik_t = 3.5;      // tloušťka horní části překladu
lista_h = 2.5;       // plastová lišta pinů pod deskou

// ---- Tang Nano 20K (výkres Sipeed v3921, deska v3923) ----
tL = 54.04; tW = 22.55; tT = 1.6; tR = 2.2;
t_pin1 = 2.61;       // první pin od konce s USB-C, rozteč 2,54
t_pin_y = 1.115;     // řady pinů od okraje (rozteč řad 20,32)
t_pin_nad = 1.4;     // změřeno: o kolik piny (s cínem) vyčnívají nad horní stranu desky
function t_pin_x(i) = t_pin1 + (i-1)*2.54;
// opěrky v rozích: mezi koncem desky a lištou krajního pinu
t_oper_usb = [0.05, 1.15];   // lišta 1. pinu začíná na 1,34
t_oper_hdmi = [52.3, 54.0];  // lišta 20. pinu končí na 52,14
t_roh_y = 2.4;               // do desky: tlačítka S1/S2 od 2,7, nožičky HDMI od 3,25
// překlad přes piny č. 3 (mezi S1/S2 a FPGA, LEDky začínají až na 9,2)
t_cip_x = [t_pin_x(3)-1.3, t_pin_x(3)+1.3];
t_cip_stisk = 0.1;           // jen lehce: opěrky jsou až v rozích, desku neprohýbat
t_cip_oblouk = 3.5;          // nad deskou uprostřed (FPGA a drobné součástky)
// překlad přes HDMI: tlačí na rohy desky přímo nad opěrkami
t_hdmi_x = [50.5, 54.0];     // za 54 nic, tam se zasouvá HDMI kabel
t_hdmi_tlak = [52.4, 54.0];  // dosedá jen za posledním pinem
t_hdmi_stisk = 0.3;
t_hdmi_oblouk = 7.5;         // změřeno: HDMI konektor 5,8 nad deskou

// ---- Raspberry Pi Pico (datasheet) ----
pL = 51; pW = 21; pT = 1.0;
p_diry = [[2,4.8],[2,16.2],[49,4.8],[49,16.2]]; p_dira_d = 2.1;
p_kolik_d = 1.75;
p_pin_y = 1.61;              // řady pinů od okraje (rozteč 17,78)
p_x = [0.5, 3.5];            // překlad podél desky kolem díry na x = 2
p_tlak = [3.3, 6.3];         // dosedá kolem díry (y od okraje), micro-USB začíná asi na 6,6
p_stisk = 0.3;
p_oblouk = 4.5;              // micro-USB je vysoký asi 3

// ---- rozmístění: Pico vedle Tangu, otočené (USB na stejné straně jako HDMI) ----
mezera = 20;                 // mezi hranami desek, vejdou se sloupky obou
pY0 = tW + mezera;
pX0 = tL/2 + pL/2;           // USB Pica na X = pX0, druhý konec na pX0 - pL
module na_pico() translate([pX0, pY0, 0]) mirror([1,0,0]) children();   // Pico: x podél od USB

zakl = [[-7, -vule-sl-2], [tL+4, pY0+pW+vule+sl+2]];

module zrcadlo_y(w) { children(); translate([0,w,0]) mirror([0,1,0]) children(); }
module kvadr(x, y, z) translate([x[0],y[0],z[0]]) cube([x[1]-x[0], y[1]-y[0], z[1]-z[0]]);

// ================= základna =================
module sloupek(x, vyska, sroub_x=undef) difference() {
  kvadr(x, [-vule-sl, -vule], [-0.01, vyska]);
  if (sroub_x != undef) translate([sroub_x, -vule-sl/2, vyska-vlozka_h]) cylinder(d=vlozka, h=vlozka_h+1);
}
module operka(x) {   // malá polička pod roh desky, zespodu zkosená (tiskne se bez podpor)
  hull() {
    kvadr(x, [-vule-0.01, t_roh_y+0.2], [H-lista_h, H]);
    kvadr(x, [-vule-0.01, -vule], [H-lista_h-t_roh_y-0.6, H-lista_h]);
  }
}
module tang_sloupky() zrcadlo_y(tW) {
  sloupek([-4, 1.15], H);                                       // u USB-C, jen opěrka
  operka(t_oper_usb);
  sloupek([t_pin_x(3)-sl/2, t_pin_x(3)+sl/2], H+tT+t_pin_nad-t_cip_stisk, t_pin_x(3));
  sloupek([54-sl, 54], H+tT-t_hdmi_stisk, 54-sl/2);              // u HDMI: opěrka + šroub
  operka(t_oper_hdmi);
}
module pico_sloupky() na_pico() {
  zrcadlo_y(pW) for (x=[2, pL-2]) sloupek([x-sl/2, x+sl/2], H+pT-p_stisk, x);
  for (d=p_diry) {
    dy = d.y < pW/2 ? 1 : -1;        // spodní část posunutá dovnitř desky, od pinů pryč
    dx = d.x < pL/2 ? -0.5 : 0.5;
    translate([d.x+dx, d.y+dy, -0.01]) { cylinder(d1=8, d2=5, h=4); cylinder(d=5, h=H-1); }
    translate([d.x, d.y, H-3]) cylinder(d=3, h=3);
    translate([d.x, d.y, H-0.01]) cylinder(d=p_kolik_d, h=pT+0.5);
  }
}
module zakladna() {
  translate([0,0,-zakl_t]) linear_extrude(zakl_t)
    offset(zakl_R) offset(-zakl_R) translate(zakl[0]) square(zakl[1]-zakl[0]);
  tang_sloupky();
  pico_sloupky();
}

// ================= překlady (souřadnice jako v sestavě) =================
// y0..y1: kde se dotýká desky (od okraje dovnitř), zt: spodek oblouku
module preklad(w, x, cap_x, sroub_x, z_dotyk, z_oblouk, dotyk_y, vyrezy=[]) {
  zt = z_oblouk + nosnik_t;
  difference() {
    union() {
      zrcadlo_y(w) {
        kvadr(cap_x, [-vule-sl, -vule], [z_dotyk, zt]);                 // nad sloupkem
        kvadr(x, [-vule-sl, dotyk_y[1]], [z_dotyk, zt]);                // noha až na desku
      }
      kvadr(x, [-vule-sl, w+vule+sl], [z_oblouk, zt]);                  // oblouk přes desku
    }
    zrcadlo_y(w) {
      for (v=vyrezy) kvadr(v[0], v[1], v[2]);
      translate([sroub_x, -vule-sl/2, z_dotyk-1]) {
        cylinder(d=sroub_volna, h=30);
        cylinder(d=6, h=1+vlozka_vule);
        translate([0,0,1+pod_hlavou]) cylinder(d=hlava_d, h=30);
      }
    }
  }
}
module preklad_tang_cip() preklad(tW, [t_cip_x[0], t_cip_x[1]], [t_pin_x(3)-sl/2, t_pin_x(3)+sl/2], t_pin_x(3),
  H+tT+t_pin_nad, H+tT+t_cip_oblouk, [0, t_roh_y-0.2]);
module preklad_tang_hdmi() preklad(tW, t_hdmi_x, [54-sl, 54], 54-sl/2,
  H+tT, H+tT+t_hdmi_oblouk, [0, t_roh_y],
  vyrezy=[[[t_hdmi_x[0]-1, t_hdmi_tlak[0]], [-vule-0.01, t_roh_y+0.01], [H+tT-1, H+tT+t_pin_nad+1]]]);   // nad 20. pinem
module preklad_pico_lok() preklad(pW, p_x, [2-sl/2, 2+sl/2], 2,
  H+pT, H+pT+p_oblouk, [0, p_tlak[1]],
  vyrezy=[[[p_x[0]-1, p_x[1]+1], [-vule-0.01, p_tlak[0]], [H+pT-1, H+pT+2.5]],        // nad piny
          [[0.9, 3.1], [3.7, 5.9], [H+pT-1, H+pT+0.8]]]);                               // špička kolíku
module preklad_pico(konec=0) na_pico() if (konec==0) preklad_pico_lok(); else translate([pL,pW,0]) rotate(180) preklad_pico_lok();

// ================= desky jen pro obrázek =================
module tang_deska() {
  color("#1d1f22") translate([0,0,H]) linear_extrude(tT) offset(tR) offset(-tR) square([tL,tW]);
  color("#c0c4c8") { translate([-0.8,6.8,H+tT]) cube([7.5,9,3.2]); translate([39.5,3.8,H+tT]) cube([15,15,6.3]); }
  color("#9aa0a6") translate([2,4.5,H-1.5]) cube([13,13.5,1.5]);   // microSD zespodu
  color("#303338") translate([8.4,5,H+tT]) cube([10.3,10.3,0.9]); // FPGA
  for (i=[0:5]) color("#ffb000") translate([9.4+i*1.45,18,H+tT]) cube([0.9,1.6,0.6]);
  color("#e8e8e8") for (y=[2.7,tW-5.4]) translate([0.6,y,H+tT]) cube([5.2,2.7,1.5]);  // S1, S2
  zrcadlo_y(tW) for (i=[1:20]) {
    color("#222") translate([t_pin_x(i)-1.27, t_pin_y-1.27, H-lista_h]) cube([2.54,2.54,lista_h]);
    color("gold") translate([t_pin_x(i)-0.32, t_pin_y-0.32, H-lista_h-6]) cube([0.64,0.64,6+tT+t_pin_nad]);
  }
  for (i=[1,2,5,6,7,8,9]) translate([t_pin_x(i), tW-t_pin_y, H-lista_h-14]) {   // použité dupont kabely
    color("#111") translate([-1.25,-1.25,0]) cube([2.5,2.5,14]);
    color(["red","black","","","purple","blue","green","yellow","orange"][i-1]) translate([0,0,-8]) cylinder(d=1.4,h=8);
  }
}
module pico_deska() na_pico() {
  color("#2e8b3e") translate([0,0,H]) cube([pL,pW,pT]);
  color("#c0c4c8") translate([-1.3,6.6,H+pT]) cube([5.6,7.8,2.8]);
  color("#e8e8e8") translate([11,7,H+pT]) cube([4,3,1.5]);
  color("#303338") translate([20,6.5,H+pT]) cube([7,7,0.9]);
  zrcadlo_y(pW) for (i=[0:19]) {
    color("#222") translate([1.37+i*2.54-1.27, p_pin_y-1.27, H-lista_h]) cube([2.54,2.54,lista_h]);
    color("gold") translate([1.37+i*2.54-0.32, p_pin_y-0.32, H-lista_h-6]) cube([0.64,0.64,6+pT+1.5]);
  }
}

module sestava() {
  color("#c9ced4") zakladna();
  tang_deska(); pico_deska();
  color("#e08a2c") { preklad_tang_cip(); preklad_tang_hdmi(); preklad_pico(0); preklad_pico(1); }
}

// tiskové polohy: překlady vzhůru nohama (rovná horní plocha na podložce)
module na_podlozku(z_vrch) translate([0,0,z_vrch]) mirror([0,0,1]) children();
if (dil=="sestava") sestava();
if (dil=="zakladna") translate([0,0,zakl_t]) zakladna();
if (dil=="preklad_tang_cip") na_podlozku(H+tT+t_cip_oblouk+nosnik_t) preklad_tang_cip();
if (dil=="preklad_tang_hdmi") na_podlozku(H+tT+t_hdmi_oblouk+nosnik_t) preklad_tang_hdmi();
if (dil=="preklad_pico") na_podlozku(H+pT+p_oblouk+nosnik_t) preklad_pico_lok();
// zkouška: roh základny u USB-C Tangu s opěrkami a sloupky překladu přes piny č. 3
if (dil=="zkouska") translate([0,0,zakl_t]) intersection() { zakladna(); kvadr([-8, 13], [-vule-sl-3, tW+vule+sl+0.8], [-zakl_t-1, 40]); }
