pista=int(input("Quanto mede a pista em km?"))
voltas=int(input("Quantas voltas são?"))
DistanciaTotal=pista*voltas
tempo=int(input("Como está o clima?\n (1=bom tempo) \n (2=chuvoso)"))
print("A distância que vai ser percorrida na prova é:", pista*voltas)
if tempo == 1:
    print("A Aston Martin gastou:",round(DistanciaTotal/3.4),"litros, isso equivale a",round(DistanciaTotal/3.4*2.5),"€")
    print("A Ferrari gastou:",round(DistanciaTotal/3),"litros, isso equivale a",round(DistanciaTotal/3*2.5),"€")
else:
    print("A Aston Martin gastou:",round(DistanciaTotal/3),"litros, isso equivale a",round(DistanciaTotal/3*2.5),"€")
    print("A Ferrari gastou:",round(DistanciaTotal/2.7),"litros, isso equivale a",round(DistanciaTotal/2.7*2.5),"€")


