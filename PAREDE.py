a = float(input("Digite a Altura (m): "))
l = float(input("Digite a Largura (m): "))


area = a * l
litros = area / 2

# Exibição formatada
print('A Dimensão = {}x{}m. A área é {}m². A quantidade de litros necessária é {} Litros.'.format(a, l, area, litros))
