# API Python com FastAPI, Docker e CI no GitHub Actions

![CI Pipeline](https://github.com/iagopazdev/api-python-docker-github/actions/workflows/ci.yml/badge.svg)

Projeto prático de **DevOps e Engenharia de Software** que demonstra o ciclo completo de uma API Python conteinerizada com **Docker** e validada automaticamente por uma pipeline de **Integração Contínua (CI)** no **GitHub Actions** a cada `push` na branch `main`.

---

## Sobre o Projeto

A aplicação consiste em uma API desenvolvida em **Python 3.12** com **FastAPI**, acompanhada de:
* Testes automatizados com **pytest** (ex.: validação do endpoint de saúde `/health`).
* Empacotamento em container via **Dockerfile** (`api-python-devops`).
* Pipeline de CI configurada em `.github/workflows/ci.yml` que executa automaticamente o checkout do código, instala dependências, roda os testes e valida o build da imagem Docker.
* Diagrama da arquitetura do fluxo (`Api-python-docker-github.drawio`).

### Fluxo da Pipeline (CI)

1. **Trigger:** `git push` na branch `main`.
2. **3a. Checkout do código:** baixa o repositório no runner `ubuntu-latest` (`actions/checkout@v4`).
3. **Configurar Python 3.12:** prepara o ambiente Python (`actions/setup-python@v5`).
4. **Instalar dependências:** atualiza o `pip` e instala os pacotes do `requirements.txt`.
5. **3b. Rodar pytest:** executa `python -m pytest` para garantir que os testes passam antes do build.
6. **3c. Docker Build:** constrói a imagem `docker build -t api-python-devops .`.
7. **Status:** retorna `Success` apenas se todas as etapas passarem sem erros (execução validada em ~29s no commit `cb554e7`).

---

## Estrutura Básica

```text
api-python-docker-github/
├── .github/
│   └── workflows/
│       └── ci.yml
├── app/
│   └── main.py
├── tests/
│   └── test_main.py
├── Dockerfile
├── requirements.txt
└── README.md
```

---

## Como Executar Localmente

### 1. Build da imagem Docker
```bash
docker build -t api-python-devops .
```

### 2. Executar o container
```bash
docker run -p 8000:8000 api-python-devops
```

### 3. Testar o endpoint de saúde
Acesse no navegador ou via `curl`:
```bash
curl http://localhost:8000/health
```
Resposta esperada:
```json
{
  "status": "ok"
}
```

### 4. Rodar os testes localmente
```bash
python -m pytest
```

---

## Erros Encontrados e Correções (Troubleshooting)

Durante a implementação local (Linux/Lubuntu) e a execução da pipeline no GitHub Actions, os seguintes problemas foram identificados e corrigidos:

### 1. Erro de permissão no Docker local (`docker.sock`)
* **Sintoma:** falha ao executar comandos `docker` sem `sudo` por falta de permissão no socket do Docker.
* **Causa:** o usuário atual não fazia parte do grupo `docker`.
* **Correção:** inclusão do usuário no grupo e recarregamento da sessão:
  ```bash
  sudo usermod -aG docker $USER
  newgrp docker
  ```

### 2. Falha na etapa `3b. Rodar pytest` no GitHub Actions
* **Sintoma:** o workflow falhou em 8 segundos com erro de coleta e pulou a etapa `3c. Docker Build`:
  ```text
  from app.main import app
  E   ModuleNotFoundError: No module named 'app'
  ```
* **Causa:** ao executar `pytest` diretamente no runner do GitHub Actions, o diretório raiz do projeto não foi adicionado automaticamente ao `sys.path` do Python, impedindo o `tests/test_main.py` de importar o módulo `app.main`.
* **Correção:** alteração do comando no `.github/workflows/ci.yml` de `pytest` para `python -m pytest`, forçando o Python a incluir o diretório atual no `PYTHONPATH`:
  ```yaml
  - name: 3b. Rodar pytest
    run: python -m pytest
  ```
* **Resultado:** após o commit `cb554e7`, a pipeline completou com **Status: Success** (job `test-and-build` finalizado em 27s).

### 3. Avisos não bloqueantes observados nos logs
* **`StarletteDeprecationWarning`:** alerta informativo sobre o uso de `httpx` com `starlette.testclient` (não impede a execução dos testes).
* **`Node.js 20 is deprecated`:** aviso do GitHub Actions informando que actions antigas (`actions/checkout@v4` / `actions/setup-python@v5`) foram executadas sobre Node.js 24 (não quebra o build).

---

## Onde Esse Projeto é usado em uma Empresa ?

Esse mesmo padrão arquitetural é a base de times de **Desenvolvimento, DevOps e Plataforma (SRE)** em empresas de tecnologia, bancos, e-commerce e telecomunicações:

* **Microsserviços e APIs de produção:** o **FastAPI** é amplamente utilizado para criar APIs rápidas, gateways, serviços de integração, automações internas e endpoints de inferência para IA/ML.
* **Padronização de ambientes ("funciona na minha máquina"):** o **Docker** garante que a aplicação rode da mesma forma no notebook do desenvolvedor, no servidor de testes (staging) e na nuvem (AWS ECS, EKS, EC2 ou Google Cloud Run).
* **Qualidade contínua e prevenção de bugs:** o **GitHub Actions (CI)** impede que código quebrado chegue à branch principal (`main`), rodando testes unitários e validando o build da imagem automaticamente a cada Pull Request ou push.
* **Base para Entrega Contínua (CD):** em um cenário corporativo completo, após o passo `3c. Docker Build`, a pipeline envia a imagem para um registro (ex.: **Amazon ECR** ou **Docker Hub**) e faz o deploy automático em produção.

---

## Tecnologias Utilizadas

* **Python 3.12** & **FastAPI**
* **pytest** (Testes automatizados)
* **Docker** (Conteinerização)
* **Git** & **GitHub Actions** (Versionamento e CI)
* **Linux (Lubuntu)** & **VS Code**
* **Draw.io** (Diagramação da arquitetura)

---

## Autor

Desenvolvido por **Iago Paz** — [github.com/iagopazdev](https://github.com/iagopazdev)
  
