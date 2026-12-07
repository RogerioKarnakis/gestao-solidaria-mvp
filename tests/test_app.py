import pytest
from app import create_app, db
from app.models import Familia, ItemEstoque


@pytest.fixture
def client():
    app = create_app(
        {
            "TESTING": True,
            "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        }
    )

    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            item = ItemEstoque(nome="Cesta Básica", quantidade=10)
            db.session.add(item)
            db.session.commit()
        yield client


def test_pagina_inicial_carrega(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Atendimento no P" in response.data


def test_cadastrar_e_buscar_familia(client):
    response = client.post(
        "/cadastro",
        data={
            "nome": "Ana Souza",
            "cpf": "222.333.444-55",
            "endereco": "Rua das Flores, 10",
            "dependentes": 3,
        },
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert b"Ana Souza" in response.data

    busca = client.get("/?busca=Ana")
    assert busca.status_code == 200
    assert b"222.333.444-55" in busca.data


def test_entrega_com_baixa_no_estoque(client):
    with client.application.app_context():
        familia = Familia(
            nome="Carlos Lima",
            cpf="111.222.333-44",
            endereco="Av. Central, 50",
            dependentes=2,
            ativo=True,
        )
        db.session.add(familia)
        db.session.commit()
        familia_id = familia.id
        item_id = ItemEstoque.query.first().id

    response = client.post(
        f"/entrega/{familia_id}",
        data={"item_id": item_id, "quantidade": 2},
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert b"Entrega registrada! Novo saldo de Cesta B" in response.data
    assert b"8 un." in response.data


def test_bloqueio_estoque_insuficiente(client):
    with client.application.app_context():
        familia = Familia(
            nome="Maria Silva",
            cpf="999.888.777-66",
            endereco="Rua B, 20",
            dependentes=1,
            ativo=True,
        )
        db.session.add(familia)
        db.session.commit()
        familia_id = familia.id
        item_id = ItemEstoque.query.first().id

    response = client.post(
        f"/entrega/{familia_id}",
        data={"item_id": item_id, "quantidade": 50},
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert b"Estoque insuficiente" in response.data
