from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="API de tarefas", version="1.0.0")

# Armazenamento em memória: reiniciar o processo limpa as tarefas.
_tarefas: dict[int, dict[str, int | str | bool]] = {}
_proximo_id = 1


class TarefaIn(BaseModel):
    titulo: str


class TarefaUpdate(BaseModel):
    titulo: str
    concluida: bool


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/tarefas", status_code=201)
def criar_tarefa(tarefa: TarefaIn) -> dict[str, int | str | bool]:
    global _proximo_id
    nova = {"id": _proximo_id, "titulo": tarefa.titulo, "concluida": False}
    _tarefas[_proximo_id] = nova
    _proximo_id += 1
    return nova


@app.get("/tarefas")
def listar_tarefas() -> list[dict[str, int | str | bool]]:
    return list(_tarefas.values())


@app.get("/tarefas/{tarefa_id}")
def obter_tarefa(tarefa_id: int) -> dict[str, int | str | bool]:
    tarefa = _tarefas.get(tarefa_id)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return tarefa


@app.put("/tarefas/{tarefa_id}")
def atualizar_tarefa(tarefa_id: int, atualizacao: TarefaUpdate) -> dict[str, int | str | bool]:
    tarefa = _tarefas.get(tarefa_id)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    tarefa["titulo"] = atualizacao.titulo
    tarefa["concluida"] = atualizacao.concluida
    return tarefa
