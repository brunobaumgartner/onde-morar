# Onde Morar

Aplicacao fullstack para analise geografica multicriterio de moradia no estado do Rio de Janeiro.

## Arquitetura

- `backend/`: FastAPI organizado em `api`, `schemas`, `models`, `repositories` e `services`.
- `frontend/`: Next.js com Leaflet, painel analitico, filtros e heatmap.
- `database/`: schema SQLite e seed mock.
- `etl/`: importadores e servicos base para dados reais futuros.

O banco principal local e SQLite, criado automaticamente em:

```text
backend\data\onde_morar.db
```

## Como Rodar Localmente

Backend:

```powershell
cd C:\Users\consbq\Projetos_Bruno\codex_cli\onde-morar
py -m venv backend\.venv
.\backend\.venv\Scripts\python -m pip install -r backend\requirements.txt
.\backend\.venv\Scripts\python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 --app-dir backend
```

Frontend, em outro terminal:

```powershell
cd C:\Users\consbq\Projetos_Bruno\codex_cli\onde-morar\frontend
npm.cmd install
npm.cmd run dev
```

Acesse:

- Frontend: http://localhost:3000
- API: http://localhost:8000
- Swagger: http://localhost:8000/docs

## Como Rodar com Docker

Docker e opcional. O projeto continua usando SQLite dentro do volume `sqlite_data`.

```powershell
cd C:\Users\consbq\Projetos_Bruno\codex_cli\onde-morar
docker compose up --build
```

## Dados Mock

O seed local popula:

- Belford Roxo
- Duque de Caxias
- Nova Iguacu
- Rio de Janeiro
- Sao Goncalo

Tambem cria tres niveis espaciais:

- `municipio`
- `regiao_analitica`
- `celula_mapa`

Para resetar os mocks locais, apague o SQLite e reinicie o backend:

```powershell
Remove-Item .\backend\data\onde_morar.db
```

## Modos de Visualizacao

- `Municipios`: mostra poligonos agregados por municipio.
- `Regioes analiticas`: mostra unidades internas de cada municipio.
- `Celulas do mapa`: mostra uma malha retangular inicial, preparada para evoluir para grid hexagonal.
- `Heatmap`: usa os centros das regioes e intensidade calculada por score.

Selecionar um municipio centraliza o mapa automaticamente. Clicar em uma regiao abre popup no mapa e preenche o resumo lateral.

## Score

Cada regiao tem scores separados:

- seguranca
- transporte
- preco
- comercio
- saude

O score final dinamico usa somente filtros ativos:

```text
score_final = soma(score_criterio * peso_criterio) / soma(pesos ativos)
```

Se somente seguranca estiver ativa, o score final usa apenas seguranca. Se seguranca e transporte estiverem ativos, usa apenas esses dois. Se nenhum filtro ativo tiver peso positivo, o score final retorna `0`.

A funcao reutilizavel fica em:

```text
backend\app\services\score_service.py
```

## Endpoints

- `GET /api/regioes`: lista regioes por `tipo_regiao`, `municipio` e `zoom`.
- `GET /api/heatmap`: retorna pontos de heatmap com score base.
- `POST /api/score/calcular`: recalcula score usando pesos e filtros ativos.
- `GET /api/regioes/{id}`: retorna detalhe completo da regiao.
- `GET /api/municipios`: lista municipios disponiveis.
- `GET /api/camadas`: lista camadas disponiveis no mapa.
- `GET /api/config`: retorna configuracao persistida.
- `PUT /api/config`: salva configuracao persistida.

## ETL

A pasta `etl/` foi preparada para dados reais futuros:

- `etl/importadores`: contratos e importadores para IBGE, INEP, saude, OpenStreetMap, criminalidade e mercado imobiliario.
- `etl/normalizacao`: malha retangular inicial.
- `etl/servicos`: orquestracao de importadores.
- `etl/fontes`: local sugerido para arquivos brutos.

Nesta etapa, os dados reais ainda nao sao baixados automaticamente por padrao. Os mocks em `database/seed.sql` mantem a aplicacao funcional.

## Malha Municipal Real do IBGE

Ja deixei a ingestao preparada para substituir os poligonos municipais mock pelos limites reais do IBGE para o RJ.

Fonte oficial consultada:

- Malha Municipal do IBGE: https://www.ibge.gov.br/geociencias/organizacao-do-territorio/malhas-territoriais/15774-malhas

Script para baixar a malha oficial do RJ e gerar o arquivo local usado pelo projeto:

```powershell
cd C:\Users\consbq\Projetos_Bruno\codex_cli\onde-morar\etl
.\..\backend\.venv\Scripts\python .\servicos\gerar_municipios_reais_ibge.py
```

Esse script gera:

```text
database\municipios_ibge_rj.json
```

Na proxima inicializacao do backend, se esse arquivo existir, a API substitui automaticamente os poligonos municipais mock pelos limites reais do IBGE para:

- Belford Roxo
- Duque de Caxias
- Nova Iguaçu
- Rio de Janeiro
- São Gonçalo

Nesta etapa, apenas a camada de `municipio` passa a usar a malha oficial. As `regioes_analiticas` e `celulas_mapa` continuam mockadas e preparadas para evolucao futura.
