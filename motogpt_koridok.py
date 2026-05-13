import random

def gyors_kor(sec):
    if sec < 105:
        return True
    else:
        return False
    
igaz = 0
for i in range(1, 121):
    if gyors_kor(random.randint(90, 120)):
        igaz += 1


szazalek = igaz / 120 * 100
print(f"a 120 korbol {igaz} volt 105 masodpercnel gyorsabb")
print(f"ez az osszes kor {round(szazalek, 2)}%-a")