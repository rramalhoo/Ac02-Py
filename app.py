#funções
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


#Criação personagem
vidaPersonagem = 100

print("--------Criando personagem--------")
nomePersonagem = input("Nome do personagem: ")

print("")

print("--------Classe do personagem--------")
print("1 para Guerreiro")
print("2 para Mago")
print("3 para Arqueiro")
nmPersonagem = int(input("Classe do personagem:"))
classeGuerreiro = "Guerreiro"
classeMago = "Mago"
classeArqueiro = "Arqueiro"

if nmPersonagem == 1:
    classePersonagem = classeGuerreiro
elif nmPersonagem == 2:
    classePersonagem = classeMago
elif nmPersonagem == 3:
    classePersonagem = classeArqueiro
else:
    classePersonagem = "Nenhuma"
    

print("")
print("--------Força personagem--------")
forcaPersonagem = int(input("Força do personagem:"))


print("")
print("--------Valor da magia--------")
valorMagia = int(input("Valor da magia:"))


print("")
print("--------Valor da agilidade--------")
valorAgilidade  = int(input("Valor da agilidade:"))
print ("")




#Calculo Poder + Classificação
poder = calcPoder(forcaPersonagem, valorMagia, valorAgilidade)
classificacao = calcClassificacao(poder)
print("--------Classificação--------")
print ("")

print(f"Sua classificação é {classificacao}")


print ("")
print ("")
print ("")
print("--------Resultado--------")
print(f"O nome escolido foi: {nomePersonagem}")
print(f"A classe escolida foi: {classePersonagem}")
print(f"A força é: {forcaPersonagem}")
print(f"O valor da magia é: {valorMagia}")
print(f"O valor da agilidade é: {valorAgilidade}")
print("--------------------------")
print(f"O poder total é: {poder}")
print(f"E sua classificação é: {classificacao}")
print("-----------------------------")
print("")
print("")






#Batalhas
continuar = input("Continuar para batalhas ? (s/n) ")
oponentesDerrotados = 0

while vidaPersonagem > 0 and continuar == "s":
    vidaOponente = 100
    ataqueOponente = 30
    defesaOponente = 10



    while vidaOponente > 0 and vidaPersonagem > 0:
        print(f"Sua vida atual: {vidaPersonagem}")
        print(f"Vida atual do oponente: {vidaOponente}")

        critico = input("Realizar um ataque crítico? (s/n): ")
        danoCausado = calcDano(poder, defesaOponente, critico)
        vidaOponente = vidaOponente - danoCausado    
        print(f"Dano causado: {danoCausado}")

        if vidaOponente <= 0:
            print("O oponente foi derrotado!")
            oponentesDerrotados = oponentesDerrotados + 1
        else:
            danoRecebido = calcDano(ataqueOponente, poder, "n")
            vidaPersonagem = vidaPersonagem - danoRecebido
            print(f"Dano recebido: {danoRecebido}")   

        if vidaPersonagem <= 0:
            print(f"Vida atual: {vidaPersonagem}")
            print("--------Você perdeu--------")
        else:
            continuar = input("Continuar batalhas? (s/n)")


#Relatório Final

print("")
print("--------Relatório Final--------")
print(f"Nome do personagem: {nomePersonagem}")
print(f"Classe do personagem: {classePersonagem}")
print(f"Poder total: {poder}")
print(f"Classificação: {classificacao}")
print(f"Oponentes derrotados: {oponentesDerrotados}")
print("-------------------------------")
