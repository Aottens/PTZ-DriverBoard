#!/usr/bin/env python3
"""The owner's shopping list: every part JLC does not assemble, with its mating parts (BRD-08).

  python3 hardware/sourcing/owner_bom.py [boards]      default: parts for one board

The list starts from the schematic: every part without an LCSC field is the owner's to buy (jumpers, test points
and mounting holes aside), so a part added to the schematic stops this script until BUY below says what to buy for
it. BUY maps a part's value and footprint to the things to order per part: the part itself, the plug that mates
with it, crimp contacts, a socket.

The shops are inside the EU. An order from LCSC pays, since July 2026, EUR 3 of duty per kind of product and a
handling fee on top: about EUR 22 on a parcel worth USD 22 (the owner's cart, 2026-11-11), so the loose parts come
from Reichelt and ride with the modules from TinyTronics. Prices and stock are tables here, read on the shops' pages on READ in
a browser; nothing is checked when this script runs.

Writes owner_bom.md (one table, ordered by bring-up step) and owner_bom_reichelt.csv (article number and quantity of
every Reichelt line in stock, and the TSR the owner waits for).
"""
import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import netlist  # noqa: E402

READ = "2026-12-10"         # the day the shop pages below were read
REICHELT = "https://www.reichelt.com/nl/nl/a-p{}.html"      # the number finds the page, whatever stands before it
SHIPPING = 6.95             # DPD to the Netherlands up to 10 kg, reichelt.com/shippingcosts
TT = "https://www.tinytronics.nl/en/"
IN, LOW = "in stock", "limited"      # a stock text that starts with "no" is not in stock
# Reichelt's article -> (page number, maker and part number, euro each with 21 % VAT, stock on READ)
R = {
    "JST B2P-VH-B": (190557, "JST B2P-VH-B", 0.25, IN),
    "JST VH2P BU": (185107, "JST VHR-2N", 0.10, IN),
    "JST VH CKS": (185113, "JST SVH-21T-P1.1", 0.10, IN),
    "JST XH4P ST": (185075, "JST B4B-XH-A", 0.20, LOW),
    "JST XH4P BU": (185087, "JST XHP-4", 0.07, LOW),
    "JST XH1 CKS": (405981, "JST SXH-001T-P0.6", 0.04, IN),
    "JST PH3P ST": (185050, "JST B3B-PH-K-S", 0.20, "no: expected 2027-02-01"),
    "JST PH3P BU": (185042, "JST PHR-3", 0.05, IN),
    "JST PH4P ST": (185051, "JST B4B-PH-K-S", 0.17, LOW),
    "JST PH4P BU": (185043, "JST PHR-4", 0.05, IN),
    "JST PH CKS": (185072, "JST SPH-002T-P0.5S", 0.05, IN),
    "RAD 105 100/35": (42401, "Frei, no part number", 0.07, IN),
    "LITT 37215000411": (242285, "Littelfuse 37215000411", 1.12, IN),
    "LITT 37211000411": (242278, "Littelfuse 37211000411", 1.63, IN),
    "LITT 56000001009": (229165, "Littelfuse 56000001009", 0.87, IN),
    "ECON SL40G1E": (404310, "Econ Connect SL40G1E", 0.68, IN),
    "TSR 1-2450": (116850, "Traco TSR 1-2450", 6.97, "**expected 2026-12-14**"),
}
# TinyTronics' article number (SKU) -> (page, euro each with 21 % VAT, stock on READ)
FEMALE = "cables-and-connectors/connectors/pin-headers/female/"
T = {
    "008309": ("development-boards/microcontroller-boards/with-wi-fi/"
               "espressif-esp32-s3-devkitc-1u-n16r8-16mb-flash-8mb-psram", 20.00, "no: 2 to 4 weeks"),
    "000159": (FEMALE + "40-pins-header-female", 0.46, IN),
    "000504": (FEMALE + "8-pins-header-female", 0.22, IN),
    "000498": (FEMALE + "2-pins-header-female", 0.10, IN),
    "003515": ("communication-and-signals/wireless/antennas/2.4ghz/2.4ghz-antenna-sma-ufl", 2.50, IN),
    "001759": ("communication-and-signals/ethernet/modules/w5500-ethernet-module-wiz850io-compatible", 9.00, IN),
    "005468": ("mechanics-and-actuators/motor-controllers-and-drivers/stepper-motor-controllers-and-drivers/"
               "bigtreetech-tmc2240-motor-driver-module-v1.0", 9.75, IN),
    "004634": ("sensors/magnetic-field/as5600-magnetic-angle-sensor-encoder-module", 3.00, "no"),
}
# The bring-up step (tests/hardware/bringup-rev-b.md) that solders or plugs in each part; the J3xx to J6xx ports
# and the driver sockets A301 to A601 are in step()
STEP = {"J101": 1, "F102": 1, "U101": 1, "F101": 2, "C101": 2, "C102": 2, "C103": 2, "C104": 2, "A201": 3,
        "J701": 5, "A202": 6, "J801": 8}


def step(ref):
    if ref in STEP:
        return STEP[ref]
    if ref[0] == "J" and ref[1] in "3456":
        return 7 if ref.endswith("01") else 5       # motor; home and sensor
    assert ref[0] == "A" and ref[1] in "3456", f"{ref}: no bring-up step"
    return 7


# Pieces on top of what the schematic asks: a crimp can fail, a housing can break
SPARE = {"JST VH CKS": 4, "JST XH1 CKS": 9, "JST PH CKS": 12, "JST VH2P BU": 1, "RAD 105 100/35": 1}
# (value, footprint name) -> [(Reichelt article or shop link, what it is, how many per part)]
BUY = {
    ("B4B-XH-A", "JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical"): [
        ("JST XH4P ST", "Motor connector on the board", 1), ("JST XH4P BU", "Its plug housing", 1),
        ("JST XH1 CKS", "Crimp contact for XH, 22 to 28 AWG", 4)],
    ("B2P-VH", "JST_VH_B2P-VH_1x02_P3.96mm_Vertical"): [
        ("JST B2P-VH-B", "Supply connector on the board: the B2P-VH in PBT, same pins and holes", 1),
        ("JST VH2P BU", "Its plug housing", 1), ("JST VH CKS", "Crimp contact for VH, 18 to 22 AWG", 2)],
    ("B4B-PH-K", "JST_PH_B4B-PH-K_1x04_P2.00mm_Vertical"): [
        ("JST PH4P ST", "Sensor connector on the board", 1), ("JST PH4P BU", "Its plug housing", 1),
        ("JST PH CKS", "Crimp contact for PH, 24 to 30 AWG", 4)],
    ("B3B-PH-K", "JST_PH_B3B-PH-K_1x03_P2.00mm_Vertical"): [
        ("JST PH3P ST", "Home connector on the board", 1), ("JST PH3P BU", "Its plug housing", 1),
        ("JST PH CKS", "Crimp contact for PH, 24 to 30 AWG", 3)],
    ("100 µF 35 V", "CP_Radial_D6.3mm_P2.50mm"): [("RAD 105 100/35", "Bulk capacitor 100 µF 35 V, 6.3 × 11 mm, 105 °C", 1)],
    ("T 5 A", "Fuseholder_TR5_Littelfuse_No560_No460"): [
        ("LITT 37215000411", "Motor fuse T 5 A, TR5, and a spare", 2), ("LITT 56000001009", "Fuse holder TR5", 1)],
    ("T 1 A", "Fuseholder_TR5_Littelfuse_No560_No460"): [
        ("LITT 37211000411", "Logic fuse T 1 A, TR5, and a spare", 2), ("LITT 56000001009", "Fuse holder TR5", 1)],
    ("1x4 header", "PinHeader_1x04_P2.54mm_Vertical"): [("ECON SL40G1E", "Pin header 1×40, to cut: spare I2C port and fan", 0.5)],
    ("1x2 header", "PinHeader_1x02_P2.54mm_Vertical"): [("ECON SL40G1E", "Pin header 1×40, to cut: spare I2C port and fan", 0.5)],
    ("ESP32-S3-DevKitC-1U", "ESP32-S3-DevKitC-1"): [
        ("008309", "ESP32-S3-DevKitC-1U-N16R8, the MCU module", 1),
        ("000159", "Female header 1×40, 8.5 mm: cut one 1×22 from each (TinyTronics has no 1×22)", 2),
        ("003515", "2.4 GHz antenna with its U.FL to SMA bulkhead lead", 1)],
    ("StepStick", "StepStick_Socket"): [
        ("005468", "BIGTREETECH TMC2240 V1.0 driver module with heat sink", 1),
        ("000504", "Female header 1×8, 8.5 mm: driver socket, two each", 2),
        ("000498", "Female header 1×2, 8.5 mm: driver socket, one each", 1)],
    ("WIZ850io", "WIZ850io"): [("001759", "W5500 module, WIZ850io compatible (a clone: check its pin order)", 1)],
    ("5 V 1 A SIP-3", "SIP3_DCDC_7805"): [("TSR 1-2450", "5 V regulator, 6.5 to 36 V in (see below)", 1)],
}
# Bought but not on the schematic: (article, what, how many per board, bring-up step)
NOT_ON_THE_BOARD = [("004634", "AS5600 sensor board, white, one each for pan and tilt", 2, 5)]


# Printed under the table: what is not in stock, and what to know while ordering
NOTES = """## Not in stock on 2026-12-10

**U101, the 5 V regulator (step 1).** Reichelt expects the Traco TSR 1-2450 on 2026-12-14, and the owner waits for it:
order the Reichelt cart from that day, so it ships once. If it is still out then, the **Traco TSRN 1-2450** (€14.34, in
stock on 2026-12-10, [article](https://www.reichelt.com/nl/nl/a-p124097.html)) stands in: 6.5 to 36 V in, 1 A, at most
470 µF load, pins 1 in, 2 ground, 3 out, 11.7 × 7.5 × 10.2 mm ([data sheet](https://www.tracopower.com/tsrn1-datasheet/),
Rev. October 8, 2026, p. 1, 2 and 4), so it meets POW-07 with the same height. Its pins sit 2.4 mm from the labelled
face, the TSR's 2.0 mm ([TSR 1 sheet](https://cdn-reichelt.de/documents/datenblatt/C700/TSR1-2450.pdf), Rev.
September 20, 2023, p. 4), as read from the two drawings. Look before soldering a TSRN: the pins must be nearer the
labelled face, which points into the board; if they are nearer the back, do not solder it.
Also in stock, not on the list: RECOM R-78B5.0-1.0, €11.29, 17.5 mm tall, 470 µF,
6.5 to 32 V in ([data sheet](https://cdn-reichelt.de/documents/datenblatt/D400/R-78BXX-10_L.pdf), REV 0/2014,
p. 1, 2 and 4); it is not the R-78E, which stays unfit.

**A201, the MCU module (step 3).** None of the shops has an ESP32-S3-DevKitC-1U today. TinyTronics' N8R8 is
discontinued; its N16R8 (€20.00, on the list) is expected in 2 to 4 weeks. Reichelt sells only the version without
the U.FL connector, and had none either; Kiwi Electronics has no DevKitC; Amazon was not checked. AliExpress lists
boards, but no listing was found good enough to name: check that the pin rows are 22.86 mm apart and that it is
**not an N16R16V**, whose GPIO47 and GPIO48 run at 1.8 V (ESP32-S3-WROOM-1 data sheet v1.8, p. 4 and 12; GPIO48 is a
home input here). Steps 1 and 2 do not need the module.

**J302 to J602, the home connectors (step 5): none found** that is straight and in stock (Reichelt: B3B-PH-K-S
expected 2027-02-01; TinyTronics, Kiwi and 123-3D: no loose PH header found). Head v2 names no home switch yet, and
step 5.6 can be done on the bare pads with a wire. If they must go on now: JST S3B-PH-K-S, the right-angle one,
[€0.24 at Reichelt](https://www.reichelt.com/nl/nl/a-p185057.html): same pitch and pin order, but its body lies flat
and the plug goes in sideways; the room next to each port was not checked.

**Sensor boards (step 5): none found** in stock. TinyTronics and Kiwi's Grove version are out, Reichelt lists no
AS5600. The head has two white AS5600 boards (pan and tilt): buy only the ones not yet in hand, from AliExpress
(long lead time) or wait for TinyTronics.

## While ordering

- Reichelt had "limited stock" of the XH header and housing and the PH 4-pin header: order those soon.
- The 1×22 is the only strip to cut. By calculation a 1×2 and the 1×8 beside it in a driver socket overlap by
  0.14 mm; the play of the pins in their holes takes that. Solder them with a driver module plugged in.
- The crimp contacts need a crimping tool for JST XH, PH and VH contacts.
- The fuses are Littelfuse 372 parts. Reichelt's pages give 250 V AC and no DC rating, and no lead length: the holder
  takes 4.3 mm, so cut longer leads. The DC-rated fuse `ASSEMBLY.md` names (Schurter MST 250) was not found at
  Reichelt in 5 A and 1 A."""


def main():
    boards = int(next((a for a in sys.argv[1:] if a.isdigit()), 1))
    comps = netlist.components(netlist.export(os.path.join(HERE, "..", "ptz-driver.kicad_sch")))
    need, used = {}, set()      # article -> [what, count, refs, step]
    for ref, c in sorted(comps.items()):
        if c["fields"].get("LCSC") or ref.startswith(("JP", "TP", "H")):
            continue
        key = (c["value"], c["footprint"].split(":")[1])
        assert key in BUY, f"{ref} {key}: the owner solders it, and BUY does not say what to buy for it"
        used.add(key)
        for what, text, n in BUY[key]:
            e = need.setdefault(what, [text, 0.0, [], step(ref)])
            e[1] += n * boards
            e[2].append(ref)
            e[3] = min(e[3], step(ref))
    assert used == set(BUY), f"BUY has entries no part uses: {set(BUY) - used}"
    assert set(SPARE) <= set(need), f"SPARE names lines nothing asks for: {set(SPARE) - set(need)}"
    for what, text, n, at in NOT_ON_THE_BOARD:
        need[what] = [text, n * boards, [], at]

    rows, cart, total = [], [], {"Reichelt": 0.0, "TinyTronics": 0.0}
    for article, (text, n, refs, at) in sorted(need.items(), key=lambda item: item[1][3]):
        if article in R:
            page, part, price, stock = R[article]
            shop, link = "Reichelt", f"[{article}]({REICHELT.format(page)})"
            text = f"{text} ({part})"
        else:
            page, price, stock = T[article]
            shop, link = "TinyTronics", f"[{article}]({TT}{page})"
        n = math.ceil(n)
        qty = n + SPARE.get(article, 0)
        if not stock.startswith("no"):
            total[shop] += qty * price
            if article in R:
                cart.append((article, qty))
        rows.append(f"| {at} | {text} | {', '.join(sorted(set(refs))) or 'sensors'} | {n} | {qty} | {shop} {link} | "
                    f"{price:.2f} | {qty * price:.2f} | {stock if not stock.startswith('no') else '**' + stock + '**'} |")

    with open(os.path.join(HERE, "owner_bom_reichelt.csv"), "w", newline="") as f:
        csv.writer(f, delimiter=";").writerows(cart)
    out = [f"# What the owner buys for Rev B, for {boards} board{'s' if boards > 1 else ''}", "",
           "Made by `owner_bom.py` from the schematic: every part JLC does not assemble, with its plug, contacts or socket.",
           f"Prices and stock were read on {READ}, prices with 21 % VAT. *Step* is the section of",
           "`tests/hardware/bringup-rev-b.md` that needs the part first. *Order* is *Needed* plus spares for what can",
           "fail. LCSC is not used: its parcel pays import duty per kind of product (`DECISIONS.md`).", "",
           "| Step | What | For | Needed | Order | Shop and article | € each | € line | Stock |",
           "| --- | --- | --- | --- | --- | --- | --- | --- | --- |", *rows, "",
           f"To order: Reichelt €{total['Reichelt']:.2f} (with €{SHIPPING:.2f} DPD €{total['Reichelt'] + SHIPPING:.2f}), "
           f"TinyTronics €{total['TinyTronics']:.2f} (shipping not read). `owner_bom_reichelt.csv` holds the Reichelt",
           "lines to order, the TSR included; whether Reichelt's cart takes it as an upload was not tried."]
    out += ["", NOTES]
    open(os.path.join(HERE, "owner_bom.md"), "w").write("\n".join(out) + "\n")
    print(f"owner_bom.md, owner_bom_reichelt.csv: {len(rows)} lines, {len(cart)} for Reichelt's cart, "
          f"EUR {total['Reichelt']:.2f} + {SHIPPING:.2f} shipping; TinyTronics EUR {total['TinyTronics']:.2f}")


if __name__ == "__main__":
    main()
