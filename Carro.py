dia=int(input('qual a quantidade de dias: '))
k=float(input('Qual a quantidade de Km rodados: '))

day= dia * 60
mk = k * 0.15
total=  day + mk


print('A Quantidade de dia foi {} então custara R${} + os Km rodados custara R${:.0f}, No total o valor final é R${:.2f}'.format(dia,day,mk,total))