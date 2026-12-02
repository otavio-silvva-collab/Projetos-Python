p = float(input("Digite O preço do  Produto: "))

Desconto= p * 5 /100
Final= p - Desconto
print("O Preço do Produto é R${}, Com O Desconto de 5% ,O Cliente reduziu R${:.2f} do Produto sendo assim no final ira pagar R${:.2f}".format(p,Desconto,Final))