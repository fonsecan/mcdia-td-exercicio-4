# API REST de tarefas — Exercício 4.1

API REST mínima para criar, listar, consultar e atualizar tarefas. Os dados ficam em memória e são apagados quando o servidor é reiniciado.

## Executar

```bash
python3 -m pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## Rotas

- `GET /health` — verifica se a API está ativa.
- `POST /tarefas` — recebe `{"titulo":"..."}` e cria uma tarefa.
- `GET /tarefas` — lista todas as tarefas.
- `GET /tarefas/{id}` — consulta uma tarefa; responde `404` se não existir.
- `PUT /tarefas/{id}` — recebe `{"titulo":"...","concluida":true}` e atualiza uma tarefa; responde `404` se não existir.
