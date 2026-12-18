# A gente vai ter a divida em valor de 0 e fazer uma compra de 100 teremos divida de 100
# Agora se pegarmos 300 e fizer divida += compra vamos adicionar 300 em divida

divida = 0
compra = 100
divida = divida + compra 
compra = 200 
divida = divida + compra
compra = 300
divida += compra
print(divida)