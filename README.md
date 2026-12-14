# Robot Monitoring API

API REST desenvolvida em Python com FastAPI para simular o monitoramento e o gerenciamento de uma frota de robôs. Projeto pessoal voltado ao aprendizado de desenvolvimento backend e integração de sistemas.

## Tecnologias

Python 3.12 · FastAPI · Pydantic · Uvicorn · Swagger UI

## Funcionalidades

- CRUD de robôs com ID, nível de bateria e status (`online` ou `offline`).
- Validação de dados e tratamento de erros HTTP.
- Relatório com indicadores da frota, média de bateria e identificação de robôs com bateria abaixo de 20%.

## Endpoints

| Método | Rota | Descrição |
| --- | --- | --- |
| GET | `/robots` | Listar robôs |
| GET | `/robots/{robot_id}` | Consultar por ID |
| POST | `/robots` | Cadastrar robô |
| PATCH | `/robots/{robot_id}` | Atualizar dados |
| DELETE | `/robots/{robot_id}` | Excluir robô |
| GET | `/reports` | Consultar relatório |

## Como executar

No Linux/macOS, com Python 3.12 instalado:

```bash
git clone https://github.com/EduardoAPDias/robot-monitoring-api.git
cd robot-monitoring-api
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Acesse a documentação interativa em [localhost:8000/docs](http://127.0.0.1:8000/docs) para testar a API.

## Exemplo de cadastro

`POST /robots`

```json
{
  "id": 6,
  "battery": 90,
  "status": "online"
}
```

## Próximas etapas

- [ ] Persistência de dados com SQLite.
- [ ] Organização modular do código.
- [ ] Testes automatizados.

Atualmente, a API utiliza dados simulados armazenados em memória, sem conexão com robôs físicos.

**Autor:** Eduardo Dias
