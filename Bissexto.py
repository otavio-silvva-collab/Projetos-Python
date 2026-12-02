from datetime import date
a=int(input("Digite um  ano  qualquer: "))
if a== 0:
    a=date.today().year
if a % 4 ==0 and a % 100  !=0 or a % 400 == 0:
    print("O Ano {} é bissexto".format(a))

else:

    print("O Ano {} não é bissexto".format(a))
