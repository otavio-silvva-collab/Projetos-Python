n=str(input("Digite seu nome completo: ")).strip()

print("Seu texto em letra maiscúla é {}".format(n.upper()))

print("Seu texto em letra minuscúla é {}".format(n.lower()))

print('A quantidade de letras do seu nome é {}'.format(len(n) - n.count(' ')))


print("Seu primeiro nome tem {} letras.".format(n.find("")))