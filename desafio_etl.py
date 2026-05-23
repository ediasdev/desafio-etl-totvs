import pandas as pd

print("Iniciando etapa de extração...")

usuarios = pd.read_csv("usuarios.csv")

print("Dados carregados com sucesso!\n")

print("Iniciando etapa de transformação...")

mensagens = []

for nome in usuarios["nome"]:
    mensagem = (
        f"Olá {nome}, temos uma novidade para você! "
        f"Seu limite foi atualizado com sucesso pelo Banco."
    )

    mensagens.append(mensagem)

usuarios["mensagem"] = mensagens

print("Mensagens geradas com sucesso!\n")

print("Iniciando etapa de carregamento...")

usuarios.to_csv("usuarios_atualizados.csv", index=False)

print("Arquivo salvo com sucesso!\n")

print("ETL concluído com sucesso!")