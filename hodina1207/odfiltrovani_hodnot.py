s = [2,-1,-5,3,8,-3,0]
s2 = []
print("Původní seznam: ", s)

pocet_cisel = len(s)
i=0
while i != pocet_cisel:
    if s[i] < 0:
        odstran = s.pop(i)
        pocet_cisel = len(s)
        s2 += [odstran]
    else:
        i += 1

print("Nový seznam: ", s)
print("Vyřazené hodnoty: ", s2)