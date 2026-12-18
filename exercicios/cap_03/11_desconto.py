preco = float(input("Digite o preço do produto: "))
desconto = float(input("Digite o percentual do desconto: "))

valor_desconto = preco * (desconto/100)
novo_preco = preco - valor_desconto
print(f"Valor do desconto: R${valor_desconto:.2f}")
print(f"Novo preço: R${novo_preco:.2f}")
