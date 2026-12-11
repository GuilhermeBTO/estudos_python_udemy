"""
constante = "variaveis" que não irão mudar, normalmente são
variaveis globais
convenção - o que não vai mudar fica em caixa alta
""" 

velocidade = 100
local_carro = 100

RADAR_1 = 60
LOCAL_1= 100
RADAR_RANGE = 1 

carro_no_radar1 = local_carro <= (LOCAL_1 + RADAR_RANGE) and local_carro >= (LOCAL_1 - RADAR_RANGE) 
carro_multado = (velocidade > RADAR_1) and carro_no_radar1
carro_dentro_vel = velocidade <= RADAR_1

if carro_multado:
    print("carro multado por excesso de velocidade")   
else:  
    print("Carro fora do radar ou com velocidade da via")