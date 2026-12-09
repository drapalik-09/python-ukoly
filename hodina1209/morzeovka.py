def cf(cislo):
    soucet = 0

    return soucet


x = 15874
print(f"Číslo {x} má ciferný součet {cf(x)}")


def no_diakr(pismeno):
    s_diakritikou = [ "Á", "Č", "Ď", "É", "Ě", "Í", "Ň", "Ó", "Ř", "Š", "Ť", "Ú", "Ů", "Ý", "Ž" ]   
    bez_diakritiky = [ "A", "C", "D", "E", "E", "I", "N", "O", "R", "S", "T", "U", "U", "Y", "Z" ]  
    
    if pismeno in s_diakritikou:
        s_diakritikou.index(pismeno)
        pismeno = bez_diakritiky
    return pismeno

pismeno = "Ř"
print(f"Písmeno {pismeno}: náhrada {no_diakr(pismeno)}")