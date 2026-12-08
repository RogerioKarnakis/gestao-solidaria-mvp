from flask import Blueprint, flash, redirect, render_template, request, url_for
from app import db
from app.models import Entrega, Familia, ItemEstoque

main_bp = Blueprint("main", __name__)


@main_bp.route("/", methods=["GET"])
def index():
    termo = request.args.get("busca", "").strip()
    familias = []

    if termo:
        familias = Familia.query.filter(
            (Familia.nome.ilike(f"%{termo}%"))
            | (Familia.cpf.ilike(f"%{termo}%"))
        ).all()

    itens = ItemEstoque.query.order_by(ItemEstoque.nome).all()
    return render_template(
        "index.html", familias=familias, itens=itens, termo=termo
    )


@main_bp.route("/cadastro", methods=["GET", "POST"])
def cadastrar_familia():
    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        cpf = request.form.get("cpf", "").strip()
        endereco = request.form.get("endereco", "").strip()
        dependentes = request.form.get("dependentes", 0, type=int)

        if not nome or not cpf or not endereco:
            flash("Preencha todos os campos obrigatórios.", "danger")
            return redirect(url_for("main.cadastrar_familia"))

        if Familia.query.filter_by(cpf=cpf).first():
            flash("CPF já cadastrado. Busque a família na tela inicial.", "warning")
            return redirect(url_for("main.index"))

        nova_familia = Familia(
            nome=nome,
            cpf=cpf,
            endereco=endereco,
            dependentes=dependentes,
            ativo=True,
        )
        db.session.add(nova_familia)
        db.session.commit()

        flash(f"Família {nome} cadastrada com sucesso!", "success")
        return redirect(url_for("main.registrar_entrega", familia_id=nova_familia.id))

    return render_template("entrega.html", familia=None)


@main_bp.route("/entrega/<int:familia_id>", methods=["GET", "POST"])
def registrar_entrega(familia_id):
    familia = Familia.query.get_or_404(familia_id)
    itens = ItemEstoque.query.order_by(ItemEstoque.nome).all()

    if request.method == "POST":
        item_id = request.form.get("item_id", type=int)
        quantidade = request.form.get("quantidade", 1, type=int)

        if not familia.ativo:
            flash("Família com cadastro inativo não pode receber entrega.", "danger")
            return redirect(url_for("main.alertas"))

        item = ItemEstoque.query.get(item_id)
        if not item or quantidade <= 0:
            flash("Selecione um item e uma quantidade válida.", "danger")
            return redirect(url_for("main.registrar_entrega", familia_id=familia.id))

        if item.quantidade < quantidade:
            flash(
                f"Estoque insuficiente de {item.nome}. Saldo atual: {item.quantidade} un.",
                "danger",
            )
            return redirect(url_for("main.alertas"))

        item.quantidade -= quantidade
        nova_entrega = Entrega(
            familia_id=familia.id,
            item_id=item.id,
            quantidade=quantidade,
        )
        db.session.add(nova_entrega)
        db.session.commit()

        flash(
            f"Entrega registrada! Novo saldo de {item.nome}: {item.quantidade} un.",
            "success",
        )
        return redirect(url_for("main.alertas"))

    return render_template("entrega.html", familia=familia, itens=itens)


@main_bp.route("/alertas", methods=["GET"])
def alertas():
    itens = ItemEstoque.query.order_by(ItemEstoque.nome).all()
    return render_template("alertas.html", itens=itens)
