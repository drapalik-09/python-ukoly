def cislo_na_text(hodnota):
    if hodnota >= 0 and hodnota <= 9:
        return str(hodnota)
    elif hodnota == 10:
        return "A"
    elif hodnota == 11:
        return "B"          
    elif hodnota == 12:
        return "C"
    elif hodnota == 13:
        return "D"  
    elif hodnota == 14:
        return "E"
    elif hodnota == 15:
        return "F"  
    else:
        return "?"
def z_des(cislo, zaklad): #zaklad-jaka soustava 2 8 16
    prevedene_cislo = ""
    while cislo > 0:
        zbytek = cislo % zaklad
        prevedene_cislo = cislo_na_text(zbytek) + prevedene_cislo
        cislo = cislo // zaklad
    return prevedene_cislo
10

print("Zadejte číslo v desítkové soustavě:")
cislo = int(input())
pocitani = 0
print(f"{'Desítková':<10} | {'Dvojková':<10} | {'Osmičková':<10} | {'Šestnáctková':<10}")
while  cislo >= pocitani :
    print(f"{pocitani:<10} | {z_des(pocitani, 2):<10} | {z_des(pocitani, 8):<10} | {z_des(pocitani, 16):<10}")
    pocitani += 1
