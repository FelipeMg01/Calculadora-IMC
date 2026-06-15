from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path


DB_PATH = Path(__file__).resolve().parent / "data" / "imc_registros.db"


@dataclass
class RegistroIMC:
    nome: str
    peso_kg: float
    altura_m: float
    imc: float
    classificacao: str
    criado_em: str


def conectar() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conexao = sqlite3.connect(DB_PATH)
    conexao.row_factory = sqlite3.Row
    return conexao


def criar_tabela() -> None:
    with conectar() as conexao:
        conexao.execute(
            """
            CREATE TABLE IF NOT EXISTS registros_imc (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                peso_kg REAL NOT NULL,
                altura_m REAL NOT NULL,
                imc REAL NOT NULL,
                classificacao TEXT NOT NULL,
                criado_em TEXT NOT NULL
            )
            """
        )


def calcular_imc(peso_kg: float, altura_m: float) -> float:
    return peso_kg / (altura_m * altura_m)


def classificar_imc(imc: float) -> str:
    if imc < 18.5:
        return "Abaixo do peso"
    if imc < 25:
        return "Peso normal"
    if imc < 30:
        return "Sobrepeso"
    if imc < 35:
        return "Obesidade grau I"
    if imc < 40:
        return "Obesidade grau II"
    return "Obesidade grau III"


def salvar_registro(registro: RegistroIMC) -> None:
    with conectar() as conexao:
        conexao.execute(
            """
            INSERT INTO registros_imc
                (nome, peso_kg, altura_m, imc, classificacao, criado_em)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                registro.nome,
                registro.peso_kg,
                registro.altura_m,
                registro.imc,
                registro.classificacao,
                registro.criado_em,
            ),
        )


def listar_registros() -> list[sqlite3.Row]:
    with conectar() as conexao:
        cursor = conexao.execute(
            """
            SELECT id, nome, peso_kg, altura_m, imc, classificacao, criado_em
            FROM registros_imc
            ORDER BY id DESC
            """
        )
        return cursor.fetchall()


def ler_texto(mensagem: str) -> str:
    while True:
        valor = input(mensagem).strip()
        if valor:
            return valor
        print("Informe um valor valido.")


def ler_numero(mensagem: str) -> float:
    while True:
        valor = input(mensagem).strip().replace(",", ".")
        try:
            numero = float(valor)
        except ValueError:
            print("Informe um numero valido.")
            continue

        if numero > 0:
            return numero

        print("Informe um numero maior que zero.")


def cadastrar_imc() -> None:
    print("\nNovo calculo de IMC")
    nome = ler_texto("Nome: ")
    peso_kg = ler_numero("Peso em kg: ")
    altura_m = ler_numero("Altura em metros: ")

    imc = calcular_imc(peso_kg, altura_m)
    classificacao = classificar_imc(imc)
    criado_em = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    registro = RegistroIMC(
        nome=nome,
        peso_kg=peso_kg,
        altura_m=altura_m,
        imc=imc,
        classificacao=classificacao,
        criado_em=criado_em,
    )
    salvar_registro(registro)

    print(f"\nIMC calculado: {imc:.2f}")
    print(f"Classificacao: {classificacao}")
    print("Registro salvo com sucesso.")


def mostrar_historico() -> None:
    registros = listar_registros()

    if not registros:
        print("\nNenhum registro encontrado.")
        return

    print("\nHistorico de registros")
    print("-" * 90)
    print(f"{'ID':<4} {'Nome':<20} {'Peso':>8} {'Altura':>8} {'IMC':>8}  {'Classificacao':<20} {'Data'}")
    print("-" * 90)

    for registro in registros:
        print(
            f"{registro['id']:<4} "
            f"{registro['nome'][:20]:<20} "
            f"{registro['peso_kg']:>8.2f} "
            f"{registro['altura_m']:>8.2f} "
            f"{registro['imc']:>8.2f}  "
            f"{registro['classificacao']:<20} "
            f"{registro['criado_em']}"
        )


def menu() -> None:
    criar_tabela()

    while True:
        print("\nCalculadora de IMC")
        print("1 - Calcular e salvar IMC")
        print("2 - Ver historico")
        print("0 - Sair")

        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "1":
            cadastrar_imc()
        elif opcao == "2":
            mostrar_historico()
        elif opcao == "0":
            print("Encerrando.")
            break
        else:
            print("Opcao invalida.")


if __name__ == "__main__":
    menu()
