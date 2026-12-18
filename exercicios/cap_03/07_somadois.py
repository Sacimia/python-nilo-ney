# Faça um programa que soma dois números inteiros e gere a soma deles

a = int(input("Digite qualquer numero: "))
b = int(input("Digite qualquer numero: "))

c = a+b
print(c)

#Possíveis variações 

# Em uma linha

print(f"A soma é {int(input("Digite o primeiro número inteiro: "))+int(input("Digite o segundo número inteiro: "))}")

# Retorna em uma única variavel mas com duas entradas

# 3 Try Except
def ler_inteiro(mensagem: str)->int:
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Entrada errada. Digite um número inteiro.")

num1 = ler_inteiro("Digite o número inteiro: ")
num2 = ler_inteiro("Digite o número inteiro: ")

print(f"A soma de {num1} + {num2} é {num1+num2}")

# 4 Map e split 

# Map vai ser iterador e vai retornar dois objetos como lista com split

a1, b1 = map(int, input("Digite dois numeros inteiros separados por espaços ").split())

print(f"A soma {a1} e {b1} é: {a1+b1}")