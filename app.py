# funções
def calcClassificacao(poder):
    if poder < 100:
        return "Bronze"
    elif poder < 200:
        return "Prata"
    elif poder < 500:
        return "Ouro"
    else:
        return "Lendário"

def calcPoder(forca, magia, agilidade):
    return (forca * 2) + magia + agilidade

def calcDano(ataque, defesa, danoCritico):
    dano = ataque - defesa
    
    if dano < 0:
        dano = 0
    
    if danoCritico == "s":
        dano = dano * 2
    return dano


# Criação personagem
vidaPersonagem = 100

print("--------Criando personagem--------")
nomePersonagem = input("Nome do personagem: ")

print("")
print("--------Classe do personagem--------")
print("1 para Guerreiro")
print("2 para Mago")
print("3 para Arqueiro")
nmPersonagem = int(input("Classe do personagem: "))

if nmPersonagem == 1:
    classePersonagem = "Guerreiro"
elif nmPersonagem == 2:
    classePersonagem = "Mago"
elif nmPersonagem == 3:
    classePersonagem = "Arqueiro"
else:
    classePersonagem = "Nenhuma"
    

print("")
print("--------Força personagem--------")
forcaPersonagem = int(input("Força do personagem: "))

print("")
print("--------Valor da magia--------")
valorMagia = int(input("Valor da magia: "))

print("")
print("--------Valor da agilidade--------")
valorAgilidade  = int(input("Valor da agilidade: "))
print ("")


# Calculo Poder + Classificação
poder = calcPoder(forcaPersonagem, valorMagia, valorAgilidade)
classificacao = calcClassificacao(poder)

print("--------Classificação--------")
print(f"Sua classificação é {classificacao}")

print("--------Resultado--------")
print(f"O nome escolhido foi: {nomePersonagem}")
print(f"A classe escolhida foi: {classePersonagem}")
print(f"A força é: {forcaPersonagem}")
print(f"O valor da magia é: {valorMagia}")
print(f"O valor da agilidade é: {valorAgilidade}")
print("--------------------------")
print(f"O poder total é: {poder}")
print(f"E sua classificação é: {classificacao}")
print("-----------------------------")


# Batalhas
continuar = input("Continuar para batalhas? (s/n): ").lower()
oponentesDerrotados = 0

while vidaPersonagem > 0 and continuar == "s":
    vidaOponente = 100
    ataqueOponente = 80  
    defesaOponente = 10   
    usouCritico = 0 

    print("--------Um oponente apareceu--------")

    while vidaOponente > 0 and vidaPersonagem > 0:
        print(f"Sua vida atual: {vidaPersonagem}")
        print(f"Vida atual do oponente: {vidaOponente}")

        if usouCritico == 0:
            critico = input("Realizar um ataque crítico? (s/n): ").lower()
            if critico == "s":
                usouCritico = 1
        else:
            critico = "n"
            print("(Ataque crítico já utilizado nesta batalha)")

        danoCausado = calcDano(poder, defesaOponente, critico)
        vidaOponente = vidaOponente - danoCausado    
        print(f"Você atacou e causou {danoCausado} de dano")

        if vidaOponente > 0:
            danoRecebido = calcDano(ataqueOponente, valorAgilidade, "n")
            vidaPersonagem = vidaPersonagem - danoRecebido
            print(f"O oponente revidou e causou {danoRecebido} de dano")   

    if vidaPersonagem <= 0:
        print(f"Sua vida chegou a {vidaPersonagem}.")
        print("--------Você perdeu--------")
    else:
        print("O oponente foi derrotado! ")
        oponentesDerrotados = oponentesDerrotados + 1
        continuar = input("Deseja continuar enfrentando batalhas? (s/n): ").lower()


# Relatório Final
print("--------Relatório Final--------")
print(f"Nome do personagem: {nomePersonagem}")
print(f"Classe do personagem: {classePersonagem}")
print(f"Poder total: {poder}")
print(f"Classificação: {classificacao}")
print(f"Oponentes derrotados: {oponentesDerrotados}")
print("-------------------------------")
