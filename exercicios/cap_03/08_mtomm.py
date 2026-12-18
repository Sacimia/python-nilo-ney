# Converta metros em milimetros
metros = float(input("Digite o valor em metros: "))
milimetros = metros * 100

print(f"{metros} m equivalem a {milimetros:g} mm") # Retorna sem decimal 0.0
print(f"{metros} m equivalem a {milimetros} mm")   # Retorna em decimal (float)
