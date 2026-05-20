
## 🚀 Tecnologias

- [Python 3.10+](https://www.python.org/)
- [FastAPI](https://fastapi.tiangolo.com/)
- [PostgreSQL](https://www.postgresql.org/)
- [Pydantic v2](https://docs.pydantic.dev/)

---

## 📁 Estrutura do Projeto

```
.
├── main.py          # Rotas e lógica principal da API
├── database.py      # Conexão com o banco de dados
└── README.md
```

---

## 🗄️ Banco de Dados

### Pré-requisitos

- PostgreSQL instalado e rodando
- Um banco de dados criado (ex: `cadastro_db`)

### Criando a tabela

Execute o script abaixo no seu banco PostgreSQL para criar a tabela necessária:

```sql
CREATE TABLE cadastro_de_cliente (
    id            SERIAL PRIMARY KEY,
    tipo_cliente  CHARACTER VARYING(2)   NOT NULL DEFAULT 'PJ',
    nome_cliente  CHARACTER VARYING(255) NOT NULL,
    email         CHARACTER VARYING(255) NOT NULL,
    documento     CHARACTER VARYING(18)  NOT NULL,
    inscricao_e   CHARACTER VARYING(20),
    inscricao_s   CHARACTER VARYING(20),
    isento        BOOLEAN                NOT NULL DEFAULT FALSE,
    telefone      CHARACTER VARYING(11)  NOT NULL,
    logradouro    CHARACTER VARYING(255) NOT NULL,
    numero        CHARACTER VARYING(20)  NOT NULL,
    complemento   CHARACTER VARYING(255),
    bairro        CHARACTER VARYING(100) NOT NULL,
    municipio     CHARACTER VARYING(100) NOT NULL,
    uf            CHARACTER VARYING(2)   NOT NULL,
    cep           CHARACTER VARYING(8)   NOT NULL
);
```

> **Nota:** Os campos `complemento`, `inscricao_e` e `inscricao_s` são opcionais (nullable).

### Mapeamento das colunas

| Coluna         | Tipo                  | Tamanho | Obrigatório | Descrição                                   |
|----------------|-----------------------|---------|-------------|---------------------------------------------|
| `id`           | `integer`             | —       | Auto        | Chave primária com auto-incremento          |
| `tipo_cliente` | `character varying`   | 2       | ✅          | `"PF"` ou `"PJ"`, padrão `"PJ"`            |
| `nome_cliente` | `character varying`   | 255     | ✅          | Nome completo ou razão social               |
| `email`        | `character varying`   | 255     | ✅          | E-mail de contato                           |
| `documento`    | `character varying`   | 18      | ✅          | CPF (PF) ou CNPJ (PJ), apenas dígitos      |
| `inscricao_e`  | `character varying`   | 20      | ❌          | Inscrição estadual (apenas PJ não isenta)   |
| `inscricao_s`  | `character varying`   | 20      | ❌          | Inscrição municipal                         |
| `isento`       | `boolean`             | —       | ✅          | Se PJ é isenta de inscrição estadual        |
| `telefone`     | `character varying`   | 11      | ✅          | Telefone, apenas dígitos                    |
| `logradouro`   | `character varying`   | 255     | ✅          | Rua, avenida, etc.                          |
| `numero`       | `character varying`   | 20      | ✅          | Número do endereço                          |
| `complemento`  | `character varying`   | 255     | ❌          | Apartamento, sala, etc.                     |
| `bairro`       | `character varying`   | 100     | ✅          | Bairro                                      |
| `municipio`    | `character varying`   | 100     | ✅          | Cidade                                      |
| `uf`           | `character varying`   | 2       | ✅          | Sigla do estado (ex: `"SP"`)                |
| `cep`          | `character varying`   | 8       | ✅          | CEP, apenas dígitos                         |

---

## ⚙️ Configuração

### 1. Instale as dependências

```bash
pip install fastapi uvicorn psycopg2-binary
```

### 2. Configure a conexão com o banco

No arquivo `database.py`, configure os dados de acesso:

```python
import psycopg2

def get_connection():
    return psycopg2.connect(
        host="localhost",
        port=5432,
        dbname="cadastro_db",   # nome do seu banco
        user="postgres",         # seu usuário
        password="sua_senha"     # sua senha
    )
```

### 3. Execute a API

### `POST /cliente` — Cadastrar cliente

**Body (JSON):**
```json
{
  "tipo_cliente": "PJ",
  "nome_cliente": "Empresa XPTO Ltda",
  "email": "contato@xpto.com.br",
  "documento": "12.345.678/0001-99",
  "inscricao_e": "123.456.789.000",
  "inscricao_s": null,
  "isento": false,
  "telefone": "(11) 91234-5678",
  "logradouro": "Rua das Flores",
  "numero": "100",
  "complemento": "Sala 5",
  "bairro": "Centro",
  "municipio": "São Paulo",
  "uf": "SP",
  "cep": "01310-100"
}
```

> **Dica:** Pontuações (`.`, `-`, `/`, `(`, `)`, espaços) são removidas automaticamente dos campos `documento`, `telefone`, `cep`, `inscricao_e` e `inscricao_s`.

**Resposta:**
```json
{ "mensagem": "Cliente cadastrado com sucesso!" }
```

---

### `GET /cliente/{id}` — Buscar cliente por ID

**Exemplo:** `GET /cliente/1`

**Resposta:**
```json
{
  "id": 1,
  "tipo_cliente": "PJ",
  "nome_cliente": "Empresa XPTO Ltda",
  "email": "contato@xpto.com.br",
  "documento": "12345678000199",
  "inscricao_e": "123456789000",
  "inscricao_s": null,
  "isento": false,
  "telefone": "11912345678",
  "logradouro": "Rua das Flores",
  "numero": "100",
  "complemento": "Sala 5",
  "bairro": "Centro",
  "municipio": "São Paulo",
  "uf": "SP",
  "cep": "01310100"
}
```

---

## ✅ Regras de Validação

| Regra | Detalhe |
|-------|---------|
| PF | `inscricao_e` é ignorada e definida como `null` automaticamente |
| PF | `isento` é sempre `false` |
| PJ | Deve informar `inscricao_e` **ou** marcar `isento: true` |
| PJ isenta | `inscricao_e` é ignorada e definida como `null` automaticamente |
| Todos | `uf` e `tipo_cliente` são convertidos para maiúsculas automaticamente |

---

## 📖 Documentação Interativa

Com a API rodando, acesse a documentação automática gerada pelo FastAPI:

- **Swagger UI:** [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc:** [http://localhost:8000/redoc](http://localhost:8000/redoc)