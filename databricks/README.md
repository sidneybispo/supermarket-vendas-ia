# Databricks

O workspace Databricks, os PDFs e os recursos de busca não são reproduzidos
automaticamente por este repositório. Os notebooks originais ainda precisam
ser exportados e revisados.

## Exportar os notebooks

1. No workspace Databricks, abra cada notebook do projeto.
2. Selecione **File > Export > Source file** e salve o código nesta pasta.
3. Antes de adicionar os arquivos ao Git, remova credenciais e dados
   confidenciais. Não inclua resultados das células.
4. Documente os nomes dos notebooks, a ordem de execução e suas dependências.

Para recriar a solução em outro workspace, registre também, sem segredos, os
passos de configuração do catálogo, schema, volume de PDFs, tabelas,
permissões, endpoint e índice do Vector Search, além do modelo de embeddings
usado pelo índice. Os nomes, configurações e scripts exatos devem ser
conferidos no workspace de origem.

Os PDFs devem permanecer em armazenamento autorizado e são ignorados pelo
Git. A criação e a execução de recursos podem gerar custos.
