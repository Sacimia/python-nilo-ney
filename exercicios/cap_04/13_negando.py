#*if a>b:
#    print("a maior b")
# else:
#    print("b maior a")
# *

a = input("Digite algo: ")
b = input("Digite algo de novo: ")
if not (a>b):
    print("a não é maior que b")
    if a==b:
        print("a e b são iguais")
    else:
        print("b é maior que a.")
else:
    print("a é maior que b")        