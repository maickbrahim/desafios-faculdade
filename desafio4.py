# Desafio 4 - WHILE
# Criar um sistema que: pede senha até o usuário acertar. Conta tentativas; bloqueia após 3 erros.

SENHA_CORRETA = "1234"
tentativas = 0
MAX_TENTATIVAS = 3
acertou = False

while tentativas < MAX_TENTATIVAS and not acertou:
    senha = input("Digite a senha: ")
    tentativas += 1

    if senha == SENHA_CORRETA:
        acertou = True
        print(f"Senha correta! Acesso liberado na tentativa {tentativas}.")
    else:
        restantes = MAX_TENTATIVAS - tentativas
        if restantes > 0:
            print(f"Senha incorreta! Você tem mais {restantes} tentativa(s).")
        else:
            print(f"Você errou {tentativas} vezes. Usuário bloqueado!")
