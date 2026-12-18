from fastapi import FastAPI

app = FastAPI(title="Mini Projeto DevOps")


@app.get("/")
def read_root():
    return {"message": "API rodando em container Docker!"}


@app.get("/health")
def health_check():
    return {"status": "ok"}
