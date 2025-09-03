salario = float(input("Digite o salario: "))
tempo_empresa = int(input("Digite quantos anos de empresa: "))

if salario < 2000.0 and tempo_empresa >= 5:
	bonus = salario * 0.2
elif salario < 2000.0 and tempo_empresa < 5:
	bonus = salario * 0.1
elif salario >= 2000.0 and tempo_empresa >= 5:
	bonus = salario * 0.05
else:
	bonus = 0

print("O bônus será de R$", bonus)
