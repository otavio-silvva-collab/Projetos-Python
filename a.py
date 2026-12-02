g=str(input("Digite uma frase: ")).upper()
print("Sua frase tem a letra A {} vezes".format(g.count("A")))

print('A Posição inial é {} '.format(g.find("A")+1))
print(" A posição final é {}".format(g.rfind("A")+1))