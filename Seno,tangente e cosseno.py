import math 

n = float(input("Atribua um valor ao Angulo: ")) 

rad = math.radians(n)
seno = math.sin(rad) 
cosseno = math.cos(rad) 
tangente = math.tan(rad) 


print("O Seno é {:.2f}, Enquanto o Cosseno é {:.2f}, Agora a Tangente é {:.2f}".format(seno, cosseno, tangente))
