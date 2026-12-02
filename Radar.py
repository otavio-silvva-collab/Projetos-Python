k = float(input("Digite sua velocidade: "))
k1 = (k-80)*7

if k < 80:
    print("Parabéns, continue assim!")
else:
    print("Paga a multa FI! R${:.2f}".format(k1))
