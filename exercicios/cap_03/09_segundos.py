ano = int(input("Digite o ano: "))
dias = int(input("Digite os dias: "))
horas = int(input("Digite as horas: "))
minutos = int(input("Digite os minutos: "))
segundos = int(input("Digite os segundos: "))

bissexto = (ano % 400 == 0) or (ano % 4 == 0 and ano % 100 != 0)
dias_no_ano = 366 if bissexto else 365

total_dias = dias_no_ano + dias
total_segundos = (total_dias * 86400) + (horas * 3600) + (minutos * 60) + segundos

print("Ano bissexto:", "Sim" if bissexto else "Não")
print("Total em segundos:", total_segundos)
