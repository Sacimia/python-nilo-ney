nome = input("Digite o nome do funcionario: ")
salario = float(input("Digite o salario do funcionario: "))
if salario > 1250:
    porcentagem = salario * (10/100)
    aumento = salario + porcentagem
    print(f"O salário desse {nome} é {aumento}")
else: 
    porcentagem = salario * (15/100)
    aumento = salario + porcentagem
    print(f"O salário do aumento de {nome} é {aumento}")
