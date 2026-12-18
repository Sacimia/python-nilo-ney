a = int(input("Digite o número inicial (a): "))
x = int(input("Digite o número final (x): "))

# Ajusta os limites usando if / elif / else
if a < x:
    inicio = a
    fim = x
elif a > x:
    print("Aviso: 'a' é maior que 'x'. Invertendo os limites para gerar a tabela.")
    inicio = x
    fim = a
else:
    print("'a' e 'x' são iguais. Imprimindo apenas a linha desse número.")
    inicio = a
    fim = x

i = inicio
while i <= fim:
    if i == inicio:
        print(f"\n=== Início da tabela (número {i}) ===")
    elif i == fim:
        print(f"\n=== Fim da tabela (número {i}) ===")
    else:
        print(f"\n--- Tabuada do {i} ---")

    j = inicio
    while j <= fim:
        print(f"{i} x {j} = {i * j}")
        j += 1

    i += 1
