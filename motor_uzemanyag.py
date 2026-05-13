teljesitendo_korok = int(input("adja meg a teljesitendo korok szamat \n"))
atlagos_fogyasztas = float(input("adja meg az atlagos fogyasztasat koronkent \n"))
uzemanyag_tartaly = float(input("adja meg a motor uzemanyagtartalyanak a meretet \n"))

print(f"a korok szama {teljesitendo_korok}")
print(f"atlag fogyasztas {atlagos_fogyasztas}")
print(f"tartaly merete {uzemanyag_tartaly}")

szukseges_uzemanyag = teljesitendo_korok * atlagos_fogyasztas
print(f"ennyi uzemanyag kell {szukseges_uzemanyag}")

kell_meg = szukseges_uzemanyag - uzemanyag_tartaly
if szukseges_uzemanyag <= uzemanyag_tartaly:
    print("elegendo az uzemanyag")
else:
    print(f"nem elegendo az uzemanyag, kell meg {kell_meg}")