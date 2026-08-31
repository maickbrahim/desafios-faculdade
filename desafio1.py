# Desafio 1 - IF / ELIF / ELSE
# Receber idade e renda e classificar o cliente como: Bronze, Prata, Ouro, Diamante

idade = int(input("Digite a idade do cliente: "))
renda = float(input("Digite a renda do cliente (R$): "))

if idade < 18:
    categoria = "Não classificado (menor de idade)"
elif renda >= 10000:
    categoria = "Diamante"
elif renda >= 5000:
    categoria = "Ouro"
elif renda >= 2000:
    categoria = "Prata"
else:
    categoria = "Bronze"

print(f"Cliente com {idade} anos e renda de R${renda:.2f} foi classificado como: {categoria}")
