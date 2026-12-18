celsius = float(input("Digite a temperatura em C: "))
fahrenheit = (celsius * 9/5) + 32
print(f"{celsius:.1f} C equivalem a {fahrenheit:.1f} F")


def fah(c):
    fah = (c*9/5) + 32
    return fah

celsius2 = float(input("Digite a temperatura em Celsius: "))
print(f"{fah(celsius2):.2f}")