# Copiloto de Vendas

Aplicação de consulta a pedidos em linguagem natural, com interface em
Streamlit e integração com um fluxo do Langflow. O fluxo pode usar o
Databricks para pesquisar documentos. Veja a
[visão executiva](app_vendas/README.md).

## Pré-requisitos

- Python 3.12.
- Um fluxo configurado no Langflow e acesso aos serviços utilizados por ele.
- Recursos do Databricks configurados para o projeto. Consulte
  [databricks/README.md](databricks/README.md).

## Instalação no Windows

Na raiz do projeto, no PowerShell:

```powershell
py -3.12 -m venv .venv-langflow
.\.venv-langflow\Scripts\python.exe -m pip install "langflow==1.14.1" -r .\app_vendas\requirements.txt
if (-not (Test-Path .\app_vendas\.env)) { Copy-Item .\app_vendas\.env.example .\app_vendas\.env }
```

Edite `app_vendas\.env`: informe em `LANGFLOW_API_URL` a URL de execução do
fluxo e, se necessária, em `LANGFLOW_API_KEY` uma chave de API do Langflow.
Não compartilhe esse arquivo. O Langflow e seus componentes podem exigir
outras credenciais, configuradas separadamente no próprio serviço.

## Execução

Em um terminal, configure uma senha para inicializar o Langflow e inicie-o:

```powershell
$env:LANGFLOW_SUPERUSER_PASSWORD = [System.Net.NetworkCredential]::new('', (Read-Host 'Senha do Langflow' -AsSecureString)).Password
.\.venv-langflow\Scripts\langflow.exe run
```

A variável fica disponível apenas nesse terminal. Para uma conta já
existente, defini-la não necessariamente altera a senha cadastrada. Configure
ou importe o fluxo conforme [langflow/README.md](langflow/README.md).

Em outro terminal, na raiz do projeto:

```powershell
.\.venv-langflow\Scripts\python.exe -m streamlit run .\app_vendas\app.py
```

Teste o fluxo no Langflow antes de fazer uma pergunta no Streamlit. O
funcionamento completo depende de acesso, credenciais e recursos externos
válidos; o repositório, por si só, não os cria.

## Segurança

Não publique credenciais, dados de clientes nem capturas de tela sem revisão.
O `.gitignore` exclui arquivos de ambiente, ambientes virtuais, PDFs e
exportações locais terminadas em `.local.json`. Antes de enviar alterações,
revise os arquivos preparados com `git status` e `git diff --cached`.
