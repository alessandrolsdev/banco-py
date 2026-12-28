# 🏦 Banco New - Sistema Bancário Full Stack

![Status](https://img.shields.io/badge/Status-Concluído-success) ![Docker](https://img.shields.io/badge/Docker-Enabled-blue) ![GraphQL](https://img.shields.io/badge/API-GraphQL-pink)


![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi\&logoColor=white)
![Angular](https://img.shields.io/badge/Angular-DD0031?logo=angular\&logoColor=white)
![Docker Compose](https://img.shields.io/badge/Docker%20Compose-Ready-2496ED?logo=docker\&logoColor=white)

Um sistema bancário moderno e completo, evoluído de um script CLI para uma aplicação com API GraphQL em Python, interface em Angular e ambiente em Docker. É um projeto de estudo, não um banco real.

---

## 📸 Screenshots

 * <img src="assets/preview.png" alt="Dashboard"> - Dashboard
 * <img src="assets/login-preview.png" alt="Tela de Login"> - Tela de Login

---

## 🛠️ Tecnologias Utilizadas

### Backend (API & Regras de Negócio)

* **Python 3.12** com **FastAPI**
* **Strawberry GraphQL** (API tipada e moderna)
* **SQLAlchemy** (ORM para persistência de dados)
* **Auth JWT + Passlib** (Segurança e Criptografia)
* **Docker** (Containerização)

### Frontend (Interface & UX)

* **Angular 21** (Standalone Components & Signals)
* **Angular Material 3** (Design System customizado)
* **Apollo Client** (Consumo de GraphQL com Cache)
* **Ng2-Charts** (Visualização de dados financeiros)
* **Guards & Interceptors** (Segurança de Rotas)

---

## ✨ Funcionalidades

* **🔐 Autenticação Segura:** Login com JWT e proteção de rotas.
* **💸 Operações Financeiras:** Depósitos e saques com validação de saldo e limites diários.
* **🔄 Transferências (PIX):** Transações atômicas entre contas (Tudo ou Nada).
* **📊 Dashboard Interativo:** KPIs em tempo real, gráficos de fluxo de caixa e gestão visual.
* **📑 Extrato Inteligente:** Histórico detalhado de movimentações.
* **⚙️ Configurações:** Ajuste dinâmico de limites de transação por usuário.
* **🐳 Infraestrutura:** Ambiente de desenvolvimento 100% Dockerizado.

---

## 🚀 Como Rodar o Projeto

> Você não precisa instalar Python ou Node.js localmente se tiver o **Docker**.

### Pré-requisitos

* Docker
* Docker Compose

### Passo a Passo

1. Clone o repositório:

```bash
git clone https://github.com/alessandrolsdev/banco-py.git
cd banco-py
```

2. Crie o `.env` a partir do exemplo e preencha `SECRET_KEY`:

```bash
cp .env.example .env
```

3. Suba os containers (modo desenvolvimento):

```bash
docker-compose up --build
```

4. Acesse a aplicação:

* Frontend (App): `http://localhost:4200`
* Backend (GraphiQL / Playground): `http://localhost:8000/graphql`

### 🧪 Dados de Teste (Seed)

O banco começa vazio. Para criar os usuários fictícios, abra `http://localhost:8000/graphql` e rode:

```graphql
mutation { popularBanco }
```

Essa chamada só funciona sem login enquanto não existe nenhum usuário. Depois entre com um dos CPFs de teste (ex.: `11111111111`, senha `1234`). Também dá para se cadastrar pela tela de login. Cada usuário vê e movimenta apenas as próprias contas.

---

## 🏗️ Arquitetura

O projeto segue uma arquitetura separada (Monorepo):

```
/
├── backend/        # API Python (FastAPI + Strawberry)
│   ├── main.py     # Entrypoint
│   ├── schema.py   # Lógica GraphQL
│   ├── models.py   # Tabelas do Banco
│   └── auth.py     # Segurança
│
├── frontend/       # SPA Angular
│   ├── src/app/components  # Telas e Modais
│   ├── src/app/guards      # Proteção de Rotas
│   └── src/assets          # Imagens e Estilos
│
└── docker-compose.yml # Orquestração
```

---

## 🧩 Dicas de Desenvolvimento

* Use `docker-compose.override.yml` para ajustes locais (por exemplo, volumes com código fonte montado).
* Para desenvolvimento frontend, ative o live-reload do Angular dentro do container ou rode `ng serve` localmente apontando para a API via `proxy.conf.json`.
* Sem `SECRET_KEY`, a API gera uma chave aleatória a cada início e os logins anteriores deixam de valer.

---

## ✅ Checklist antes de produção

* [ ] Revisar políticas de segurança e adicionar rate-limiting
* [ ] Ativar HTTPS e certificados (nginx / Traefik)
* [ ] Revisar limites e regras de negócio (limites diários, antifraude)
* [ ] Backups e migrações automatizadas
* [ ] Tests unitários e E2E

---

## ✍️ Contribuições

Contribuições são bem-vindas! Abra um *issue* ou envie um *pull request* com melhorias.

---

Made with 💜 by alessandrolsdev
