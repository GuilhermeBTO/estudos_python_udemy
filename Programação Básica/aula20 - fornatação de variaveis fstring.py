"""
> - a esquerda
< - a direita
^ - centro
""" 
exemplo = "ABC"
print(f"{exemplo: >10}") # adiciona espaços à esquerda
print(f"{exemplo: <10}.") # adiciona espaços à direita
print(f"{exemplo:0^11}") # esse espaçamento também é chamado de padding
print()