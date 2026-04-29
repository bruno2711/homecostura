import pandas as pd
import datetime
import os

def listar_servicos():
    df = pd.DataFrame(pd.read_excel("banco/servicos.xlsx"))
    print(df)

def procurar_produto(tipo):
    df = pd.DataFrame(pd.read_excel("banco/tabela de preco.xlsx"))
    for index, row in df.iterrows():
        if int(row["id"]) == int(tipo):
            return row["Tipo"], row["Preço"]
        
        
def inserir_servico(pedido):
    df = pd.DataFrame([pedido])
    with pd.ExcelWriter("banco/servicos.xlsx", mode="a", engine="openpyxl", if_sheet_exists="overlay") as writer:
    # Carrega a aba existente para descobrir a última linha
        try:
            startrow = writer.book["Servico"].max_row
        except KeyError:
            startrow = 0 # Se a aba tiver outro nome
        
        df.to_excel(writer, sheet_name="Servico", index=False, header=False, startrow=startrow)

def inserir_produto(produto):
    df = pd.DataFrame([produto])
    with pd.ExcelWriter("banco/tabela de preco.xlsx", mode="a", engine="openpyxl", if_sheet_exists="overlay") as writer:
    # Carrega a aba existente para descobrir a última linha
        try:
            startrow = writer.book["Produto"].max_row
        except KeyError:
            startrow = 0 # Se a aba tiver outro nome
        
        df.to_excel(writer, sheet_name="Produto", index=False, header=False, startrow=startrow)

def iterarID():
    df = pd.DataFrame(pd.read_excel("banco/tabela de preco.xlsx"))
    if df.empty:
        return 1
    else:
        return int(df["id"].max()) + 1
    
def menu():
    opcao = input("Selecione a opcao desejada:\n"
        "1 - Registrar servico\n"
        "2 - Listar servicos\n"
        "3 - Cadastrar produto\n"
        "4 - Listar produtos\n"
        "5 - Sair\n"
        "Opcao: ")

    if opcao not in ["1", "2", "3", "4", "5"]:
        print("Opcao invalida. Tente novamente.\n")
        return
    
    match opcao:
        case "1":
            print("Registrar servico")
            nome = input("Digite o nome do cliente: ")
            produto = input("Digite o nome do produto: ")
            listar_produtos()
            tipo = input("Digite o id do tipo do produto: ")
            tipo = procurar_produto(tipo)
            quantidade = int(input("Digite a quantidade: "))

            pedido = {"Cliente": nome,
                    "Produto": produto,
                    "Tipo": tipo[0],
                    "Quantidade": quantidade,
                    "Valor/peça": float(tipo[1]),
                    "Valor total": float(tipo[1]) * quantidade,
                    "Gasto": 0, 
                    "Data_recebimento": datetime.date.today(),
                    "Data_entrega": "",
                    "Data_pagamento": "",
                    "Status": "Não pago"}
            
            inserir_servico(pedido)
            
            print("Servico registrado com sucesso!")
        case "2":
            listar_servicos()
        case "3":
            print("Cadastrar produto")
            tipo = input("Tipo do produto: ")
            preco = float(input("Preço do produto: "))
            
            produto = {"id": iterarID(),
                        "Tipo": tipo, 
                    "Preço": preco}
            
            inserir_produto(produto)
            print("Produto cadastrado com sucesso!")
        case "4":
            listar_produtos()
        case "5":
            print("Saindo...")
            exit()
        
    
def registrar_servico():
    print("Registrar servico")
    
    
    
def listar_produtos():
    df = pd.DataFrame(pd.read_excel("banco/tabela de preco.xlsx"))
    print(df)
    
    
def main():
    while True:
        menu()
    
    
if __name__ == "__main__":
    main()