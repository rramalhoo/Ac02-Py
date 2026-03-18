def calcClassificacao(poder):
    if poder < 100:
        return "Bronze"
    elif poder >=100:
        return "Prata"
    elif poder >=200:
        return "Ouro"
    else:
        return "Lendário"
    
def calcPoder(forca, magia ,agilidade):
    return (forcaPersonagem * 2) + valorMagia + valorAgilidade

    
def calcDano(ataque, defesa, danoCritico):
    dano = ataque - defesa
    
    if dano < 0:
        dano = 0
    
    if danoCritico == "S":
        dano = dano * 2
    return dano


#01- Criação personagem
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

print("")
print("--------Força personagem--------")
forcaPersonagem = int(input("Força do personagem:"))


print("")
print("--------Valor da magia--------")
valorMagia = int(input("Valor da magia:"))


print("")
print("--------Valor da agilidade--------")
valorAgilidade  = int(input("Valor da agilidade:"))




#02- Calculo Poder + Classificação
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
print("")
print("")
print("")





#03- Batalhas
continuar = input("Continuar para batalhas ? (s/n)")


while vidaPersonagem > 0 and continuar == "s":
    vidaOponente = 100
    ataqueOponente = 30
    defesaOponente = 10



while vidaOponente > 0 and vidaPersonagem > 0:
    print(f"Sua vida atual: {vidaPersonagem}")
    print(f"Vida atual do oponente: {vidaOponente}")

    











