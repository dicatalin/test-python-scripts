# calculator.py

def calculeaza_tva(pret, procent_tva=21):
    """Calculează valoarea TVA pentru un preț dat."""
    if pret < 0:
        raise ValueError("Prețul nu poate fi negativ")
    return (pret * procent_tva) / 100

def pret_total(pret, procent_tva=21):
    """Calculează prețul final (preț + TVA)."""
    tva = calculeaza_tva(pret, procent_tva)
    return pret + tva

pret=65

tva=calculeaza_tva(pret)
print(tva)
pret_final=pret_total(pret)
print(pret_final)
