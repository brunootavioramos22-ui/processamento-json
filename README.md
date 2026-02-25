# Processamento de JSON (Python)

## Objetivo
Este codigo lê um arquivo `entrada.json`, aplica padronizações/limpezas em alguns campos e gera um novo arquivo `saida.json` com os dados tratados.

## Entregáveis
- `processar_json.py` (script Python)
- `entrada.json` (arquivo de entrada)
- `saida.json` (resultado gerado)
- `README.md` (documentação)

## Requisitos
- Python 3.x

## Como executar
1. Coloque o arquivo `entrada.json` na mesma pasta do script.
2. Execute:
   ```bash
   python processar_json.py
   ```
   O arquivo saida.json será gerado na mesma pasta.

 ## Regras de processamento (lógica aplicada)
1) Limpeza de strings (nome e sobrenome):

Remove caracteres NBSP (\xa0) e espaços extras.

Exemplo: "João\xa0 " vira "João".

2) Conversão de dataRealizacao:

Entrada (BR): dd/mm/aaaa às HH:MM:SS

Saída (padrão): aaaa-mm-dd HH:MM:SS

Isso facilita armazenar e ordenar datas em sistemas.

3) Atualização do campo titulo:

O script substitui "..." no título pela data e hora extraída de dataRealizacao no formato:
dd/mm/aaaa às HH:MM:SS

4) Tratamento do campo descricao:

Se descricao vier como lista (ex.: várias frases separadas), o script junta tudo em uma única string usando espaço.

5) Conversão das datas em arquivos:

Para cada item em arquivos, se existir o campo data no formato dd/mm/aaaa,
converte para: aaaa-mm-dd 00:00:

6) Remoção de valores null (None)

O script remove valores None do JSON de forma recursiva:

Em dicionários, remove chaves com valor None

Em listas, processa cada item

## Observações

O código foi feito para evitar erros quando algum campo não existir (uso de get e verificações com isinstance).