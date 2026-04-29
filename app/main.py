from datetime import date
from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from . import models
from . import conn
import pandas as pd
from pydantic import BaseModel
from typing import Optional
from fastapi.middleware.cors import CORSMiddleware

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

# 1. Instanciamos o objeto principal
app = FastAPI()
# Configuração do CORS para o React conseguir acessar o Python
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins, # No futuro, você coloca aqui o endereço do seu site
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# 2. Criamos uma "Rota" (End-point)
@app.get("/")
def home():
    return {"mensagem": "Servidor de Costura Online!"}

@app.get("/status")
def checar_status():
    return {"status": "Operacional", "banco_dados": "Excel ativo"}


@app.get("/pedidos")
def listar_servicos_api(db: Session = Depends(conn.get_db)):
    pedidos = db.query(models.pedidos).all()
    return pedidos
    

@app.get("/produto")
def listar_produtos_api(db: Session = Depends(conn.get_db)):
    produtos = db.query(models.produto).all()
    return produtos
    

class ModeloProduto(BaseModel):
    id: Optional[int] = None
    servico: str
    preco: float

class ModeloServico(BaseModel):
    cliente: str
    peca: str
    servico_id: int
    quantidade: int
    
def iterarID():
    try:
        df = pd.read_excel("banco/tabela de preco.xlsx")
        if df.empty:
            return 1
        return df["id"].max() + 1
    except FileNotFoundError:
        return 1
    
@app.post("/registrar_produto")
def cadastrar_produto_api(item: ModeloProduto, db: Session = Depends(conn.get_db)):
    
    novo_produto = models.produto(
        servico=item.servico,
        preco=item.preco
    )
    
    db.add(novo_produto)
    db.commit()
    db.refresh(novo_produto)

    
    return {"mensagem": "Produto cadastrado com sucesso!", "produto": novo_produto}
    
@app.put("/editar_produto/{produto_id}")
def editar_produto(produto_id: int, item: ModeloProduto, db: Session = Depends(conn.get_db)):
    produto = db.query(models.produto).filter(models.produto.id == produto_id).first()
    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    
    produto.servico = item.servico
    produto.preco = item.preco
    db.commit()
    db.refresh(produto)
    
    return {"mensagem": "Produto editado com sucesso!", "produto": produto}

def procurar_produto(servico_id: int, db: Session = Depends(conn.get_db)):
    produto = db.query(models.produto).filter(models.produto.id == servico_id).first()
    if produto:
        return {"id": produto.id, "servico": produto.servico, "preco": produto.preco}
    return None
    
    
    
@app.post("/registrar_servico")
def registrar_servico_api(item: ModeloServico, db: Session = Depends(conn.get_db)):
    # 1. Busca os detalhes do produto no Banco
    dados_prod = procurar_produto(item.servico_id, db)
    
    if not dados_prod:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    # 2. Calcula os valores (Lógica que você já tinha no terminal)
    valor_total = dados_prod["preco"] * item.quantidade
    
    novo_pedido = models.pedidos(
        cliente=item.cliente,
        peca=item.peca,
        servico=dados_prod["servico"],
        quantidade=item.quantidade,
        valor_peca=dados_prod["preco"],
        valor_total=valor_total,
        data_recebimento=date.today().isoformat(),
        data_entrega="",
        data_pagamento="",
        status="Não pago"
    )

    db.add(novo_pedido)
    db.commit()
    db.refresh(novo_pedido)


    return {"mensagem": "Serviço registrado com sucesso!", "detalhes": novo_pedido}