"""
is e is not
"""
condicao = False
passou_no_if = None

if condicao:
    passou_no_if = True
    print("faça algo")
else:
    print("não faça algo")
print(passou_no_if, passou_no_if is None)
print(passou_no_if, passou_no_if is not None)

# Neste exercicio usamos o Python debugger Console + breakpoint para inspecionar
# o valor da variável passou_no_if, que é None, e verificar se ela é None ou não.