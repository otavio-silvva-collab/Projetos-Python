# Solicitando os números
a = int(input("Digite o primeiro número: "))
b = int(input("Digite o segundo número: "))
d = int(input("Digite o terceiro número: "))


maior = a
menor = a
if b < a and b < d:
    menor = b
elif d < a and d < b:
    menor = d


if b > a and b > d:
    maior = b
elif d > a and d > b:
    maior = d

# Exibindo os resultados
print("O maior valor digitado é o número {}.".format(maior))
print("O menor valor digitado é o número {}.".format(menor))
