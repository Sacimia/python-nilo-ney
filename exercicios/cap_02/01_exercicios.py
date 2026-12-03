a = 10 + 20 * 30
b = 4**2 / 30
c = (9**4 + 2) * 6 - 1
print(a)
print(b)
print(c)

# A calcula em multiplicação que tem a prioridade em 20*30=600
# Depois vem 10+600 que resultará em 610

# B calcula em exponenciação ** então 4**2=16
# Depois a divisão: 16/30 = 0.5333333

# C calcula em parenteses, dentro dele vem a potência 9^4 9**4 = 6561
# 6561 + 1 = 6562 e assim matamos o que está dentro do parenteses 
# Multiplica por 6, 6563 * 6 = 39378
# Subtraia 39378 - 1 = 39377
 
