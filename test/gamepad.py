#!/usr/bin/env python3
"""Test gamepadu na Linuxu, bez dalších balíčků.

1. Najde ovladače (/dev/input/js*) a vypíše jméno, VID:PID a verzi.
2. Z HID popisu (report descriptor) zjistí, jestli se ovladač hlásí tak,
   jak to čeká FPGA-Companion na Picu: Joystick nebo Gamepad, osy X/Y, tlačítko.
   Ovladač v režimu X (XInput, jako Xbox 360) HID popis nemá. Pico ho obsluhuje zvlášť.
3. Živě ukazuje páčky, křížový ovladač a tlačítka. Konec: Ctrl+C.

Použití: python3 test/gamepad.py [číslo, např. 0 pro /dev/input/js0]
"""
import fcntl, glob, os, struct, sys

def ioc_read(nr, size):
    return (2 << 30) | (size << 16) | (ord('j') << 8) | nr

JSIOCGAXES, JSIOCGBUTTONS = ioc_read(0x11, 1), ioc_read(0x12, 1)
JSIOCGNAME = lambda n: ioc_read(0x13, n)

def cti(cesta):
    try:
        with open(cesta) as f: return f.read().strip()
    except OSError: return "?"

APLIKACE = {(1, 2): "myš", (1, 4): "Joystick", (1, 5): "Gamepad", (1, 6): "klávesnice", (1, 8): "Multi-axis"}
OSY = {0x30: "X", 0x31: "Y", 0x32: "Z", 0x33: "Rx", 0x34: "Ry", 0x35: "Rz", 0x39: "hat (kříž)"}

def rozbor_hid(data):
    """Vrátí seznam aplikací: (jméno, osy, počet tlačítek)."""
    i, page, uloz, vysledek, hloubka, akt = 0, 0, [], [], 0, None
    usages, umin, umax, count = [], None, None, 0
    while i < len(data):
        b = data[i]; i += 1
        if b == 0xFE:                     # long item
            i += 2 + data[i]; continue
        n = [0, 1, 2, 4][b & 3]
        val = int.from_bytes(data[i:i+n], "little"); i += n
        typ, tag = (b >> 2) & 3, b >> 4
        if typ == 1:                      # global
            if tag == 0: page = val
            elif tag == 9: count = val
            elif tag == 10: uloz.append((page, count))
            elif tag == 11 and uloz: page, count = uloz.pop()
        elif typ == 2:                    # local
            if tag == 0: usages.append((page, val) if n < 4 else (val >> 16, val & 0xFFFF))
            elif tag == 1: umin = val
            elif tag == 2: umax = val
        else:                             # main
            if tag == 10:                 # collection
                if hloubka == 0 and val == 1 and usages:
                    akt = [APLIKACE.get(usages[0], "jiné (%02x:%02x)" % usages[0]), set(), 0]
                    vysledek.append(akt)
                hloubka += 1
            elif tag == 12: hloubka -= 1  # end collection
            elif tag == 8 and akt is not None and not (val & 1):   # input, ne konstanta
                if page == 9: akt[2] += (umax - umin + 1) if umin is not None and umax is not None else count
                for p, u in usages:
                    if p == 1 and u in OSY: akt[1].add(OSY[u])
            if tag in (8, 9, 11, 10): usages, umin, umax = [], None, None
    return vysledek

def info(js):
    dev = os.path.realpath(f"/sys/class/input/{js}/device")
    vid, pid, ver = (cti(f"{dev}/id/{k}") for k in ("vendor", "product", "version"))
    print(f"/dev/input/{js}: {cti(dev + '/name')}")
    print(f"  USB VID:PID {vid}:{pid}, verze {ver}")
    rd, d = None, dev                     # HID popis je o pár úrovní výš (…/0003:VID:PID.N/)
    for _ in range(4):
        d = os.path.dirname(d)
        if os.path.exists(f"{d}/report_descriptor"): rd = f"{d}/report_descriptor"; break
    if rd is None:
        print("  bez HID popisu")
        print("  -> nejspíš režim X (XInput). FPGA-Companion ho obsluhuje zvlášť jako Xbox ovladač (max. 2 kusy).")
        return
    apps = rozbor_hid(open(rd, "rb").read())
    for jmeno, osy, tlac in apps:
        print(f"  HID aplikace: {jmeno}, osy: {', '.join(sorted(osy)) or '-'}, tlačítek: {tlac}")
    ok = any(j in ("Joystick", "Gamepad") and {"X", "Y"} <= o and t >= 1 for j, o, t in apps)
    print("  -> FPGA-Companion by ho měl poznat jako joystick: " + ("ANO" if ok else "NE (chybí Joystick/Gamepad s osami X, Y a tlačítkem)"))

def smer(x, y, prah=16000):
    s = ("nahoru " if y < -prah else "dolů " if y > prah else "") + ("vlevo" if x < -prah else "vpravo" if x > prah else "")
    return s.strip() or "střed"

def zive(js):
    fd = os.open(f"/dev/input/{js}", os.O_RDONLY)
    na = struct.unpack("B", fcntl.ioctl(fd, JSIOCGAXES, b"\0"))[0]
    nb = struct.unpack("B", fcntl.ioctl(fd, JSIOCGBUTTONS, b"\0"))[0]
    osy, tl = [0] * na, [0] * nb
    print(f"\n{na} os, {nb} tlačítek. Hýbej páčkami a mačkej tlačítka (Ctrl+C konec):")
    while True:
        _, val, typ, num = struct.unpack("IhBB", os.read(fd, 8))
        # počáteční stav os (0x80) přeskočit: před prvními daty z ovladače hlásí Linux minimum
        if typ & 0x02 and not typ & 0x80 and num < na: osy[num] = val
        if typ & 0x01 and num < nb: tl[num] = val
        kriz = smer(osy[na-2], osy[na-1]) if na >= 6 else "-"
        radek = (f"levá páčka: {smer(osy[0], osy[1]):14} kříž: {kriz:14} "
                 f"osy: {' '.join('%+6d' % v for v in osy)}  tlačítka: "
                 + " ".join(str(i) if v else "." for i, v in enumerate(tl)))
        print("\r" + radek + "  ", end="", flush=True)

def main():
    jss = sorted(os.path.basename(p) for p in glob.glob("/dev/input/js*"))
    if not jss:
        print("Žádný joystick/gamepad (/dev/input/js*) nenalezen. Je zapojený přímo v PC?"); return 1
    for js in jss: info(js)
    vyber = f"js{sys.argv[1]}" if len(sys.argv) > 1 else jss[0]
    try: zive(vyber)
    except KeyboardInterrupt: print()
    except PermissionError: print(f"\nNemám právo číst /dev/input/{vyber}.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
