# Langflow

O fluxo depende de serviços e credenciais externos. Para transferi-lo entre
instâncias, exporte-o no Langflow por **Projects > More > Export**, sem
selecionar **Save with my API keys**.

Antes de versionar o JSON, revise todos os campos, inclusive código de
componentes personalizados, variáveis, URLs e informações comerciais. A
exportação sem chaves não garante que outros campos estejam livres de dados
sensíveis. Remova os valores privados e configure-os na instância de destino.

Arquivos terminados em `.local.json` são ignorados pelo Git para permitir
revisão antes da publicação. Após revisar e sanitizar o fluxo, salve uma
cópia com outro nome, por exemplo `fluxo.json`, e inclua-a no repositório.

Na instância de destino, use **Projects > Upload a flow** para importar o
arquivo revisado. Configure as variáveis e conexões necessárias, valide o
fluxo no Playground e atualize a URL e a chave de API no arquivo local
`app_vendas\.env`.
