#!/usr/bin/env python3
"""Test USB hubu a všech gamepadů najednou (Linux, bez dalších balíčků).

1. Vypíše huby, co v nich je zapojené a jestli se to vejde do limitů firmwaru Pica.
2. Živě ukazuje všechny gamepady a hlavně to, co by z nich FPGA-Companion
   poslal do Amigy/C64: směr, FIRE a 2. tlačítko.
3. Hlásí každé připojení a odpojení. Když zařízení vypadne samo, nestačí
   napájení, nebo zlobí hub či kabel.

Použití: python3 test/hub_gamepad.py            (konec Ctrl+C)
         python3 test/hub_gamepad.py --jednou   (jen výpis, bez živé části)
"""
import fcntl, glob, os, select, struct, sys, time
from gamepad import JSIOCGAXES, JSIOCGBUTTONS, cti, info, ioc_read

USB = "/sys/bus/usb/devices"
JSIOCGAXMAP = ioc_read(0x32, 64)
ABS_X, ABS_Y, ABS_HAT0X, ABS_HAT0Y = 0, 1, 0x10, 0x11

# limity FPGA-Companion v1.4.38 na Picu (config.h, tusb_config.h)
MAX_ZARIZENI, MAX_HID, MAX_HUBU = 4, 6, 2

# tlačítka A (FIRE) a B z map FPGA-Companion (usb_controller_maps.h), počítáno od 0
MAPY = {
    ("0079", "0006"): (2, 1),    # DragonRise / "USB Joystick"
    ("046d", "c216"): (1, 2),    # Logitech F310 v režimu D
}
PRAH = 16384                     # firmware: osa z 0-255 pod 0x40 nebo nad 0xC0


# ---------------- USB strom ----------------
def usb_zarizeni():
    """{port: popis} všech USB zařízení kromě kořenových hubů."""
    v = {}
    for d in glob.glob(f"{USB}/[0-9]*-*"):
        port = os.path.basename(d)
        if ":" in port: continue
        jmeno = " ".join(cti(f"{d}/product").split())
        v[port] = dict(id=f"{cti(d + '/idVendor')}:{cti(d + '/idProduct')}", jmeno=jmeno if jmeno != "?" else "",
                       hub=cti(f"{d}/bDeviceClass") == "09", rychlost=cti(f"{d}/speed"), proud=cti(f"{d}/bMaxPower"),
                       vlastni=int(cti(f"{d}/bmAttributes") or "0", 16) & 0x40 if cti(f"{d}/bmAttributes") != "?" else 0,
                       hid=sum(cti(i) == "03" for i in glob.glob(f"{d}/{port}:*/bInterfaceClass")))
    return v

def popis(z):
    druh = "hub " if z["hub"] else ""
    return f"{druh}{z['id']} {z['jmeno']}".strip()

def vypis_huby(v):
    huby = sorted(p for p in v if v[p]["hub"])
    if not huby: print("Žádný USB hub nenalezen (kromě těch uvnitř PC)."); return
    for h in huby:
        z = v[h]
        print(f"HUB {z['id']} {z['jmeno']}, port {h}, {z['rychlost']} Mb/s, "
              f"vlastní napájení podle popisu: {'umí' if z['vlastni'] else 'NE'}")
        pod = sorted(p for p in v if p.startswith(h + "."))
        for p in pod:
            print(f"    {p:9} {popis(v[p])}, {v[p]['rychlost']} Mb/s, max. {v[p]['proud']}")
        if not pod: print("    (nic v něm není)"); continue
        zar = [p for p in pod if not v[p]["hub"]]
        hid, hubu = sum(v[p]["hid"] for p in zar), 1 + len(pod) - len(zar)
        ok = len(zar) <= MAX_ZARIZENI and hid <= MAX_HID and hubu <= MAX_HUBU
        print(f"    u Pica by to bylo: zařízení {len(zar)}/{MAX_ZARIZENI}, HID rozhraní {hid}/{MAX_HID}, "
              f"hubů {hubu}/{MAX_HUBU} -> {'vejde se' if ok else 'MOC, něco odpoj'}")


# ---------------- gamepady ----------------
def pro_firmware(osy, tlac, mapa):
    """Co by poslal FPGA-Companion: kříž má přednost, jinak levá páčka."""
    x, y = osy.get(ABS_HAT0X, 0), osy.get(ABS_HAT0Y, 0)
    if abs(x) <= PRAH and abs(y) <= PRAH:
        x, y = osy.get(ABS_X, 0), osy.get(ABS_Y, 0)
    s = [n for n, je in (("NAHORU", y < -PRAH), ("DOLŮ", y > PRAH), ("VLEVO", x < -PRAH), ("VPRAVO", x > PRAH)) if je]
    s += [n for n, i in zip(("FIRE", "TL.2"), mapa) if i < len(tlac) and tlac[i]]
    return s

class Pad:
    def __init__(self, js):
        self.js, d = js, os.path.realpath(f"/sys/class/input/{js}/device")
        self.jmeno = " ".join(cti(f"{d}/name").split())
        self.mapa = MAPY.get((cti(f"{d}/id/vendor"), cti(f"{d}/id/product")), (0, 1))
        self.fd = os.open(f"/dev/input/{js}", os.O_RDONLY | os.O_NONBLOCK)
        n = fcntl.ioctl(self.fd, JSIOCGAXES, b"\0")[0]
        self.kody = fcntl.ioctl(self.fd, JSIOCGAXMAP, bytes(64))[:n]
        self.osy, self.tlac = {}, [0] * fcntl.ioctl(self.fd, JSIOCGBUTTONS, b"\0")[0]
        self.videno = set()          # co už tester vyzkoušel

    def cti(self):
        data = os.read(self.fd, 8 * 64)
        for _, val, typ, num in struct.iter_unpack("IhBB", data):
            # počáteční stav os (0x80) přeskočit: před prvními daty z ovladače hlásí Linux minimum
            if typ & 2 and not typ & 0x80 and num < len(self.kody): self.osy[self.kody[num]] = val
            if typ & 1 and num < len(self.tlac): self.tlac[num] = val
            if not typ & 0x80: self.videno |= set(self.stav())

    def stav(self): return pro_firmware(self.osy, self.tlac, self.mapa)

    def radek(self):
        t = " ".join(str(i + 1) for i, v in enumerate(self.tlac) if v) or "-"
        chybi = [n for n in ("NAHORU", "DOLŮ", "VLEVO", "VPRAVO", "FIRE", "TL.2") if n not in self.videno]
        return (f"{self.js} {self.jmeno[:26]:26} | Amiga: {' '.join(self.stav()) or '-':22} | tlačítka: {t:10} | "
                + ("zbývá zkusit: " + " ".join(chybi) if chybi else "VŠE OK"))


# ---------------- živá část ----------------
def zive():
    print("\nHýbej páčkami a křížem, mačkej tlačítka. Zkus i všechna zařízení najednou. Konec Ctrl+C.\n")
    pady, usb, radku, dalsi = {}, usb_zarizeni(), 0, 0
    def smaz():
        nonlocal radku
        if radku: print(f"\033[{radku}A\033[J", end="")
        radku = 0
    def hlas(text): smaz(); print(time.strftime("%H:%M:%S ") + text)
    def zavri(js):
        os.close(pady.pop(js).fd)
    try:
        while True:
            if time.monotonic() >= dalsi:
                dalsi = time.monotonic() + 0.3
                nove = usb_zarizeni()
                for p in sorted(set(usb) - set(nove)): hlas(f"- ODPOJENO  {p} {popis(usb[p])}")
                for p in sorted(set(nove) - set(usb)): hlas(f"+ připojeno {p} {popis(nove[p])}")
                usb = nove
                for js in map(os.path.basename, glob.glob("/dev/input/js*")):
                    if js not in pady:
                        try: pady[js] = Pad(js)
                        except OSError: pass       # těsně po připojení ještě nejsou práva, zkusí se znovu
            for fd in select.select([p.fd for p in pady.values()], [], [], 0.1)[0]:
                js = next(j for j, p in pady.items() if p.fd == fd)
                try: pady[js].cti()
                except BlockingIOError: pass
                except OSError: zavri(js)          # gamepad zmizel
            smaz()
            radky = [pady[j].radek() for j in sorted(pady)] or ["(žádný gamepad)"]
            sirka = os.get_terminal_size().columns - 1 if sys.stdout.isatty() else 200
            print("\n".join(r[:sirka] for r in radky), flush=True)
            radku = len(radky)
    finally:
        for js in list(pady): zavri(js)

def main():
    vypis_huby(usb_zarizeni())
    print()
    jss = sorted(os.path.basename(p) for p in glob.glob("/dev/input/js*"))
    for js in jss: info(js)
    if not jss: print("Žádný gamepad (/dev/input/js*) nenalezen.")
    if "--jednou" in sys.argv: return 0
    try: zive()
    except KeyboardInterrupt: print()
    return 0

if __name__ == "__main__":
    sys.exit(main())
