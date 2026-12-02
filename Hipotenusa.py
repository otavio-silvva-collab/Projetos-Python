from math import hypot
o=float(input("Digite o Comprimento da Cateto Oposto: "))
a=float(input("Digite o comprimento do cateto Adjacente: "))
h= hypot(o,a)


print("A hipotenusa é {:.2f} ".format(h))