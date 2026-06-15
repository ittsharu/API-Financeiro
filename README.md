# Sistema de Gestão Financeira Pessoal — API REST
### Prof. William Ribeiro — CEUB | Desenvolvimento de Sistemas 2026

---

## Tecnologias
- Python 3.11+
- Django 5.0
- Django REST Framework 3.15
- SQLite (banco de dados)

---

## Como rodar o projeto

```bash
# 1. Criar e ativar o ambiente virtual (VENV)
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

# 2. Instalar dependências
pip install -r requirements.txt

# 3. Criar as migrações (gera as tabelas no banco)
python manage.py makemigrations despesas
python manage.py makemigrations receitas
python manage.py migrate

# 4. Criar superusuário (para acessar o admin)
python manage.py createsuperuser

# 5. Rodar o servidor
python manage.py runserver
```

Acesse: http://127.0.0.1:8000

Admin: http://127.0.0.1:8000/admin

---

## Estrutura de Dados (Diagrama)

```
┌──────────────────────────────────────┐
│              despesas                │
├──────────────────────────────────────┤
│ id              integer  PK          │
│ descricao       varchar(255)         │
│ valor           decimal(10,2)        │
│ categoria       varchar(50)          │
│ data_vencimento date                 │
│ data_pagamento  date (nullable)      │
│ status          varchar(20)          │
│ observacao      text (nullable)      │
│ criado_em       timestamp            │
│ atualizado_em   timestamp            │
└──────────────────────────────────────┘

┌──────────────────────────────────────┐
│              receitas                │
├──────────────────────────────────────┤
│ id               integer  PK         │
│ descricao        varchar(255)        │
│ valor            decimal(10,2)       │
│ categoria        varchar(50)         │
│ data_prevista    date                │
│ data_recebimento date (nullable)     │
│ status           varchar(20)         │
│ observacao       text (nullable)     │
│ criado_em        timestamp           │
│ atualizado_em    timestamp           │
└──────────────────────────────────────┘
```

---

## Endpoints da API

### CRUD 1 — Despesas `/api/despesas/`

| Método | Rota | Ação |
|--------|------|------|
| GET | /api/despesas/ | Listar despesas |
| POST | /api/despesas/ | Cadastrar despesa |
| GET | /api/despesas/{id}/ | Buscar por ID |
| PUT | /api/despesas/{id}/ | Editar completo |
| PATCH | /api/despesas/{id}/ | Editar parcial |
| DELETE | /api/despesas/{id}/ | Excluir |

### CRUD 2 — Receitas `/api/receitas/`

| Método | Rota | Ação |
|--------|------|------|
| GET | /api/receitas/ | Listar receitas |
| POST | /api/receitas/ | Cadastrar receita |
| GET | /api/receitas/{id}/ | Buscar por ID |
| PUT | /api/receitas/{id}/ | Editar completo |
| PATCH | /api/receitas/{id}/ | Editar parcial |
| DELETE | /api/receitas/{id}/ | Excluir |

---

## Arquitetura em Camadas (conforme slide do professor)

```
financeiro_pessoal/          ← Projeto principal
│
├── financeiro_pessoal/
│   ├── settings.py          ← Configurações + INSTALLED_APPS
│   └── urls.py              ← Roteamento principal
│
├── despesas/                ← App CRUD Despesas
│   ├── migrations/          ← Migrações do banco
│   ├── models.py            ← Camada Model (tabela despesas)
│   ├── serializers.py       ← Camada Serializer (JSON)
│   ├── views.py             ← Camada View (lógica CRUD)
│   ├── urls.py              ← Camada Rotas/URLs
│   ├── admin.py             ← Interface Admin
│   └── tests.py             ← Testes unitários
│
├── receitas/                ← App CRUD Receitas
│   ├── migrations/          ← Migrações do banco
│   ├── models.py            ← Camada Model (tabela receitas)
│   ├── serializers.py       ← Camada Serializer (JSON)
│   ├── views.py             ← Camada View (lógica CRUD)
│   ├── urls.py              ← Camada Rotas/URLs
│   ├── admin.py             ← Interface Admin
│   └── tests.py             ← Testes unitários
│
├── manage.py
└── requirements.txt
```

---

## Exemplo de JSON para testar

### Cadastrar Despesa (POST /api/despesas/)
```json
{
  "descricao": "Aluguel",
  "valor": "1500.00",
  "categoria": "moradia",
  "data_vencimento": "2026-06-10",
  "status": "pendente"
}
```

### Cadastrar Receita (POST /api/receitas/)
```json
{
  "descricao": "Salário Junho",
  "valor": "3500.00",
  "categoria": "salario",
  "data_prevista": "2026-06-05",
  "status": "recebido"
}
```
