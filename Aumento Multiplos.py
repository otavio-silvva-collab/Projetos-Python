s = float(input("Digite seu salário: R$"))

if s > 1250:
    h = s * 10 / 100
else:
    h = s * 15 / 100

h1 = s + h
print("O Seu salário de R${:.2f} passara a ser R${:.2f}".format(s, h1))
