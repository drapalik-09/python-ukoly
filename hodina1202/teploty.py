#Program pro praci se seznamem teplot
def prumer (seznam):
    pocet_teplot = len(seznam)
    soucet = 0
    i=0
    while i < pocet_teplot:
        soucet += seznam[i]
        i += 1 
    return soucet / pocet_teplot

teploty=[2, 5.8, 9.8, -7.8,  4, 3, -2.4, -3.5] #hranaté závorky definují datovou strukturu
print(teploty.append)
print(teploty)
print(prumer(teploty))