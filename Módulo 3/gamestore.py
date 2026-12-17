import pandas as pd

vendas = [
    {"jogo": "Castlevania", "categoria": "Plataforma", "quantidade": 5, "preco": 249.90},
    {"jogo": "Minecraft", "categoria": "Sandbox", "quantidade": 12, "preco": 99.90},
    {"jogo": "Resident Evil 4", "categoria": "Terror", "quantidade": 4, "preco": 199.90},
    {"jogo": "Baldur's Gate 3", "categoria": "RPG", "quantidade": 7, "preco": 199.90},
    {"jogo": "EA Sports FC", "categoria": "Esporte", "quantidade": 8, "preco": 299.90},
    {"jogo": "Terraria", "categoria": "Sandbox", "quantidade": 15, "preco": 29.90},
    {"jogo": "Dark Souls III", "categoria": "RPG", "quantidade": 3, "preco": 159.90},
    {"jogo": "Silent Hill 2", "categoria": "Terror", "quantidade": 6, "preco": 249.90},
    {"jogo": "Stardew Valley", "categoria": "Simulacao", "quantidade": 10, "preco": 24.90},
    {"jogo": "Cyberpunk 2077", "categoria": "RPG", "quantidade": 9, "preco": 199.90},
    {"jogo": "Forza Horizon 5", "categoria": "Corrida", "quantidade": 4, "preco": 249.90},
    {"jogo": "Hades", "categoria": "Roguelike", "quantidade": 11, "preco": 73.90}
]

df = pd.DataFrame(vendas)
print(df)
print(df.shape) # Exiba a quantidade de registros (linhas) existentes;
print(df[df["jogo"] == "Castlevania"]) # Exiba o nome e o preço do primeiro jogo;
df.loc[len(df)] = ["Doki Doki Literature Club!", "Visual Novel", 67, 25.00] # Adicione um novo jogo de sua escolha ao DataFrame;
df.loc[df["jogo"] == "Minecraft", "preco"] = 89.90 # Altere o preço do Minecraft para R$ 89,90;
jogos = df["jogo"].tolist()
print(jogos) # Crie uma nova lista contendo somente os nomes dos jogos cadastrados.

print(df)

# Jogos pertencentes à categoria RPG;
# Alunos chamados Maria E com nota maior que 8
rpg = df[(df["categoria"] == "RPG")]
print(rpg)
# Jogos com preço inferior a R$ 100,00;
menorquecem = df[(df["preco"] <= 99.99)]
print(menorquecem)
# Jogos que venderam pelo menos 10 unidades;
dezunidades = df[(df["quantidade"] >= 10)]
# Jogos da categoria RPG com preço superior a R$ 180,00.
rpg180 = df[(df["categoria"] == "RPG") & (df["preco"] > 180.00)] 
print(rpg180)