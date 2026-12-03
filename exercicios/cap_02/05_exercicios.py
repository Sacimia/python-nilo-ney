# Escreva um programa que calcule a soma de tres variaveis e imprima o resultado na tela.

# Programa 1 
a = 10
b = 20
c = 30
soma = a+b+c
print("O resultado da soma é: ", soma)

# Programa 2 - Inteiros integers
a1 = int(input("Digite qualquer números: "))
b1 = int(input("Digite qualquer números: "))
c1 = int(input("Digite qualquer números: "))

somando = a1 + b1 + c1
print(somando)

# Programa 3 - Float em input
n1 = float(input("Digite qualquer numero: "))
n2 = float(input("Digite qualquer numero: "))
n3 = float(input("Digite qualquer numero: "))

resultado = n1 + n2 + n3
print(resultado)

# Programa 4 - Função def
def somar_tres(x, y, z):
    return x + y + z

a2, b2, c2 = 42, 32, 25
print(somar_tres(a2, b2, c2))

# Programa 5 - Função nativa sum
r = 8
t = 3
y = 6
print(sum([a, b, c]))

# Notas do Programa 5
# Vai utilizar uma lista [a, b, c], dentro dos colchetes cria uma coleção ordenada
# que será chamado de lista e que vai agrupar tres variaveis. 
# O sum exige um objeto iterável na entrada
