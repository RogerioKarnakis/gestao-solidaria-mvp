from datetime import datetime, timezone
from app import db


class Familia(db.Model):
    __tablename__ = "familias"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    cpf = db.Column(db.String(14), unique=True, nullable=False)
    endereco = db.Column(db.String(200), nullable=False)
    dependentes = db.Column(db.Integer, default=0, nullable=False)
    ativo = db.Column(db.Boolean, default=True, nullable=False)

    entregas = db.relationship("Entrega", backref="familia", lazy=True)


class ItemEstoque(db.Model):
    __tablename__ = "itens_estoque"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(80), unique=True, nullable=False)
    quantidade = db.Column(db.Integer, default=0, nullable=False)


class Entrega(db.Model):
    __tablename__ = "entregas"

    id = db.Column(db.Integer, primary_key=True)
    familia_id = db.Column(
        db.Integer, db.ForeignKey("familias.id"), nullable=False
    )
    item_id = db.Column(
        db.Integer, db.ForeignKey("itens_estoque.id"), nullable=False
    )
    quantidade = db.Column(db.Integer, nullable=False)
    data_entrega = db.Column(
        db.DateTime, default=lambda: datetime.now(timezone.utc)
    )
