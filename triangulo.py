ladoA = float(input("Digite o primeiro lado: "))
ladoB = float(input("Digite o segundo lado: "))
ladoC = float(input("Digite o terceiro lado: "))

# soma dos lados para saber se é maior que o terceiro lado
if (ladoA + ladoB > ladoC) and (ladoA + ladoC > ladoB) and (ladoB + ladoC > ladoA):
	
	if ladoA == ladoB == ladoC:     # todos os lados iguais
		print("Equilatero")
	elif ladoA == ladoB or ladoA == ladoC or ladoB == ladoC:    # dois lados
		print("Isosceles")
	else:                           # medidas diferentes
		print("Escaleno")
		
else:
    
	print("Nao é um triangulo")
