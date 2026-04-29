from sqlalchemy import Column, Integer, String, Float, ForeignKey
from .conn import Base

class produto(Base):
    __tablename__ = "tabela_preco"
    
    id = Column(Integer, primary_key=True, index=True)
    servico = Column(String, index=True)
    preco = Column(Float)
    status = Column(String, default="ativo")
    
class pedidos(Base):
    __tablename__ = "pedidos"
    
    id = Column(Integer, primary_key=True, index=True)
    cliente = Column(String, index=True)
    peca = Column(String, index=True)
    servico = Column(String, index=True)
    quantidade = Column(Integer)
    valor_peca = Column(Float)
    valor_total = Column(Float)
    data_recebimento = Column(String)
    data_entrega = Column(String)
    data_pagamento = Column(String)
    status = Column(String)