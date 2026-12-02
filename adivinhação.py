from random import randint

calculo= randint(0,5)

p=int(input("Qual o número que eu escolhi?: "))

if p == calculo:
    print("You Win")

else:
    print("You lost, I win heehhe My Number is {}! ".format(calculo))
