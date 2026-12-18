salario = float(input("Digite o salario: "))
porcentagem = float(input("Digite a porcentagem %: "))

aumento = salario * (porcentagem/100)
novo_salario  = salario + aumento

print("Valor do aumento: ", aumento)
print("Novo salario: ", novo_salario)