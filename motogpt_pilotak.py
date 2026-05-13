class Pilot:
    def __init__(self, pnev, csnev, nemz, rajtsz, osszp):
        self.pnev_ = pnev
        self.csnev_ = csnev
        self.nemz_ = nemz
        self.rajtsz_ = rajtsz
        self.osszp_ = osszp

pilotak = []
with open('pilottak.txt', 'r', encoding='utf-8') as forrasfajl:
    for sor in forrasfajl:
        adatok = sor.strip().split(';')
        pnev = adatok[0]
        csnev = adatok[1]
        nemz = adatok[2]
        rajtsz = int(adatok[3])
        osszp = int(adatok[4])
        pilota = Pilot(pnev, csnev, nemz, rajtsz, osszp)
        pilotak.append(pilota)


print(f"3.2 feladat: a feladatban {len(pilotak)} pilota szerepel")

print("3.3feladat: a legtobb pontot szerzett pilota:")
legtobb_pont = 0
pilota_neve = ""
pilota_nemz = ""
pilota_rajtsz = ""
pilota_osszp = ""
for i in pilotak:
    if i.osszp_ > legtobb_pont:
        legtobb_pont = i.osszp_
        pilota_neve = i.pnev_
        pilota_nemz = i.nemz_
        pilota_rajtsz = i.rajtsz_
        pilota_osszp = i.osszp_
print(pilota_neve)
print(pilota_nemz)
print(pilota_rajtsz)
print(pilota_osszp)


cs_csapat = []
csapat = input("adjon meg egy csapatnevet \n")
for i in pilotak:
    if i.csnev_ == csapat:
        cs_csapat.append(i.pnev_)

if len(cs_csapat) > 0:
    for i in range(len(cs_csapat)):
        print(f"\t {cs_csapat[i]}")
else:
    print("nincs ilyen csapat")

pontok = 0
olasz = []
for i in pilotak:
    if i.nemz_ == "spanyol":
        pontok += i.osszp_
        olasz.append(i.pnev_)
atlag = pontok / len(olasz)
print(f"3.5 feladat: a spanyol pilotak atlagos pontszama {round(atlag, 2)}")
