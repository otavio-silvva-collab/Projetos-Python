v = float(input('Digit your velocity in KM: '))

if v <= 200:
    s1 = v * 0.50
else:
    s1 = v * 0.45

print("Your payment is R${:.2f}".format(s1))