a = float(input("Digite primeiro número: "))
b = float(input("Digite segundo numero: "))
c = float(input("Digite terceiro numero: "))

if a==b==c:
    print("São iguais")

if a>b and a>c:
    maior = a
elif b>a and b>c:
    maior = b
else:
    maior = c

if a<b and a<c:
    menor = a
elif b<a and b<c:
    menor = b
else:
    menor = c
if a==b or b==c or c==a:
    print("Há dois iguais")

print(f"O numero maior é {maior}")

# Caso dois
a1 = float(input("Digite o número: "))
b1 = float(input("Digite o número: "))
c1 = float(input("Digite o número: "))

if a1 == b1 == c1:
    print("São iguais")
else:
    maior2 = max(a1,b1,c1)
    menor2 = min(a1,b1,c1)
    print(f"Maior número: {maior2}")
    print(f"Menor número: {menor2}")

    if a1 == b1 or a1 == c1 or b1 == c1:
        print("Há dois iguais")