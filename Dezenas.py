n=int(input("Informe um número: "))

unidade = [n // 1 % 10]
dezena = [n // 10 % 10]
centena = [n// 100 % 10]
milhar =[ n// 1000 % 10]

print("Pensando....... Seu número é {}" .format(n))

print("A unidade é = {}".format(unidade))
print("A dezena é = {}".format(dezena))
print("centena é = {}".format(centena))
print("A milhar é = {}".format(milhar))
