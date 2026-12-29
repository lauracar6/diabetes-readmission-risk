# Limpeza de dados: readmissão hospitalar em doentes diabéticos

## Objetivo
Prever, no momento da alta, o risco de readmissão em menos de 30 dias.

## Dados
- **Fonte:** Diabetes 130-US Hospitals (1999–2008), UCI Machine Learning Repository
- **Dados brutos:** 101 766 internamentos, 50 colunas
- **Unidade de análise:** cada linha é um internamento, não um doente

## O que observei
- Os valores em falta estão escritos como `?`.
- Em `A1Cresult` e `max_glu_serum`, `None` significa "exame não feito" e é informação.
- Não há `encounter_id` repetidos.
- Há doentes com vários internamentos (doentes únicos: **[71518]**).
- `gender` tem 3 linhas `Unknown/Invalid`.
- Várias colunas de IDs têm códigos diferentes que significam "desconhecido".
- `examide` e `citoglipton` têm um único valor.
- Outros medicamentos têm mais de 99% das linhas com o mesmo valor.
- As classes são desbalanceadas (cerca de 11% de readmissões em menos de 30 dias).

**Valores em falta (antes da limpeza)**

| Coluna | Em falta |
| --- | --- |
| `weight` | 96,86% |
| `medical_specialty` | 49,08% |
| `payer_code` | 39,56% |
| `race` | 2,23% |
| `diag_3` | 1,40% |
| `diag_2` | 0,35% |
| `diag_1` | 0,02% |

## Decisões e porquê

| Passo | Porquê |
| --- | --- |
| Remover `gender` = `Unknown/Invalid` | Apenas 3 casos, sem informação útil |
| Remover altas 11, 19, 20, 21 | O doente morreu e não pode ser readmitido |
| Remover altas 13, 14 | Cuidados paliativos (hospice), com um percurso diferente |
| Remover altas 9, 12 (24 linhas) | Não representam uma alta normal |
| Remover `weight` | Quase sempre em falta |
| Remover `payer_code` | Muitos valores em falta e específico do sistema dos EUA |
| Preencher com `Unknown`: `medical_specialty`, `race`, `diag_1` a `diag_3` | Manter as linhas sem inventar valores |
| Juntar códigos "desconhecido" em `Unknown` | Significam o mesmo |
| Remover colunas constantes | Não distinguem doentes |
| Criar `readmitted_30d` (1 se `<30`) | Alvo binário do modelo |

## Resultado
- **Dados limpos:** **[99316]** internamentos, **[46]** colunas
- **Doentes únicos:** **[69977]**
- **Proporção de readmissões:** **[0,1138 ou ~ 11 em cada 100 pacientes]**
- **Código:** `src/data/clean.py`
- **Reprodutibilidade:** stage `clean` no DVC (`dvc repro`)

## Questões em aberto
- [ ] Garantir que o mesmo doente não fica no treino e no teste.
- [ ] Decidir o que fazer com os medicamentos quase constantes (só com o treino).
- [ ] Agrupar os diagnósticos ICD-9.

## Próximos passos
Separar treino e teste por doente, fazer a EDA e o feature engineering.

## Limitações
- Dados de 1999–2008 e apenas dos EUA.
- Não serve para uso clínico sem nova validação.