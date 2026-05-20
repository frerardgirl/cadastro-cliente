from typing import Optional, Literal
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, model_validator

from database import get_connection


app = FastAPI()

# ⋆｡°✩: limpar pontuação dos dados inseridos.
def limpar_numeros(valor: Optional[str]) -> Optional[str]:
    if valor is None:
        return None

    return ''.join(filter(str.isdigit, valor))

# ⋆｡°✩: dados do cliente.
class Cliente(BaseModel):
    tipo_cliente: Literal["PF", "PJ"]

    nome_cliente: str
    email: str
    documento: str

    inscricao_e: Optional[str] = None
    inscricao_s: Optional[str] = None
    isento: bool = False

    telefone: str

    logradouro: str
    numero: str
    complemento: Optional[str] = None
    bairro: str
    municipio: str
    uf: str
    cep: str

# ⋆｡°✩: validação de dados.
    @model_validator(mode="after")
    def validar_cliente(self):
        self.tipo_cliente = self.tipo_cliente.upper()
        self.uf = self.uf.upper()

        self.documento = limpar_numeros(self.documento)
        self.telefone = limpar_numeros(self.telefone)
        self.cep = limpar_numeros(self.cep)

        if self.inscricao_e:
            self.inscricao_e = limpar_numeros(self.inscricao_e)

        if self.inscricao_s:
            self.inscricao_s = limpar_numeros(self.inscricao_s)

        if self.tipo_cliente == "PF":
            self.inscricao_e = None
            self.isento = False

        if self.tipo_cliente == "PJ":
            if not self.isento and not self.inscricao_e:
                raise ValueError(
                    "Para PJ, informe a inscrição estadual ou marque como isento."
                )

            if self.isento:
                self.inscricao_e = None

        return self

# ⋆｡°✩: cadastro do cliente
@app.post("/cliente", summary="Cadastrar Cliente")
def cadastrar_cliente(cliente: Cliente):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO cadastro_de_cliente (
                tipo_cliente,
                nome_cliente,
                email,
                documento,
                inscricao_e,
                inscricao_s,
                isento,
                telefone,
                logradouro,
                numero,
                complemento,
                bairro,
                municipio,
                uf,
                cep
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """,
            (
                cliente.tipo_cliente,
                cliente.nome_cliente,
                cliente.email,
                cliente.documento,
                cliente.inscricao_e,
                cliente.inscricao_s,
                cliente.isento,
                cliente.telefone,
                cliente.logradouro,
                cliente.numero,
                cliente.complemento,
                cliente.bairro,
                cliente.municipio,
                cliente.uf,
                cliente.cep
            )
        )

        conn.commit()

        cursor.close()
        conn.close()

        return {"mensagem": "Cliente cadastrado com sucesso!"}

    except Exception as erro:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao cadastrar cliente: {erro}"
        )

# ⋆｡°✩: buscar clientes
@app.get("/cliente/{id_cliente}", summary="Buscar Cliente")
def buscar_cliente_por_id(id_cliente: int):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT
                id,
                tipo_cliente,
                nome_cliente,
                email,
                documento,
                inscricao_e,
                inscricao_s,
                isento,
                telefone,
                logradouro,
                numero,
                complemento,
                bairro,
                municipio,
                uf,
                cep
            FROM cadastro_de_cliente
            WHERE id = %s
            """,
            (id_cliente,)
        )

        cliente = cursor.fetchone()

        cursor.close()
        conn.close()

        if cliente is None:
            raise HTTPException(
                status_code=404,
                detail="Cliente não encontrado"
            )

        return {
            "id": cliente[0],
            "tipo_cliente": cliente[1],
            "nome_cliente": cliente[2],
            "email": cliente[3],
            "documento": cliente[4],
            "inscricao_e": cliente[5],
            "inscricao_s": cliente[6],
            "isento": cliente[7],
            "telefone": cliente[8],
            "logradouro": cliente[9],
            "numero": cliente[10],
            "complemento": cliente[11],
            "bairro": cliente[12],
            "municipio": cliente[13],
            "uf": cliente[14],
            "cep": cliente[15]
        }

    except HTTPException:
        raise

    except Exception as erro:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao buscar cliente: {erro}"
        )

