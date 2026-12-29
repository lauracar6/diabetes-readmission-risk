# Dicionário de dados (dataset limpo, 46 colunas)

## Identificadores (não entram no modelo)
| Coluna | Significado | Tipo |
| --- | --- | --- |
| `encounter_id` | Identificador do internamento | ID |
| `patient_nbr` | Identificador do doente (usado para separar os dados) | ID |

## Doente
| Coluna | Significado | Tipo |
| --- | --- | --- |
| `race` | Raça registada | categórica |
| `gender` | Sexo | categórica |
| `age` | Idade em intervalos de 10 anos | ordinal |

## Internamento
| Coluna | Significado | Tipo |
| --- | --- | --- |
| `admission_type_id` | Tipo de admissão (urgência, eletiva, etc.) | categórica |
| `admission_source_id` | Origem da admissão (urgências, referenciação, etc.) | categórica |
| `discharge_disposition_id` | Destino após a alta (casa, outra instituição, etc.) | categórica |
| `time_in_hospital` | Dias de internamento (1 a 14) | numérica |
| `medical_specialty` | Especialidade do médico que admitiu | categórica |
| `num_lab_procedures` | Número de análises laboratoriais | numérica |
| `num_procedures` | Número de procedimentos, sem contar análises | numérica |
| `num_medications` | Número de medicamentos diferentes administrados | numérica |

## Utilização no ano anterior ao internamento
| Coluna | Significado | Tipo |
| --- | --- | --- |
| `number_outpatient` | Consultas em ambulatório | numérica |
| `number_emergency` | Idas às urgências | numérica |
| `number_inpatient` | Internamentos | numérica |

## Diagnósticos
| Coluna | Significado | Tipo |
| --- | --- | --- |
| `diag_1` | Diagnóstico principal (ICD-9) | categórica |
| `diag_2` | Diagnóstico secundário (ICD-9) | categórica |
| `diag_3` | Diagnóstico secundário adicional (ICD-9) | categórica |
| `number_diagnoses` | Número de diagnósticos registados | numérica |

## Análises da diabetes
| Coluna | Significado | Valores |
| --- | --- | --- |
| `max_glu_serum` | Glicose no sangue | `None` (não medida), `Norm`, `>200`, `>300` |
| `A1Cresult` | HbA1c, média do açúcar nos últimos 2 a 3 meses | `None` (não medida), `Norm`, `>7`, `>8` |

## Medicação para a diabetes
Valores: `No` (não prescrito), `Steady` (dose mantida), `Up` (dose aumentada), `Down` (dose reduzida).

`metformin`, `repaglinide`, `nateglinide`, `chlorpropamide`, `glimepiride`, `acetohexamide`, `glipizide`, `glyburide`, `tolbutamide`, `pioglitazone`, `rosiglitazone`, `acarbose`, `miglitol`, `troglitazone`, `tolazamide`, `insulin`, `glyburide-metformin`, `glipizide-metformin`, `glimepiride-pioglitazone`, `metformin-rosiglitazone`, `metformin-pioglitazone`

| Coluna | Significado | Valores |
| --- | --- | --- |
| `change` | Houve alteração na medicação para a diabetes | `Ch`, `No` |
| `diabetesMed` | Foi prescrita medicação para a diabetes | `Yes`, `No` |

## Alvo
| Coluna | Significado | Valores |
| --- | --- | --- |
| `readmitted_30d` | Readmissão em menos de 30 dias | 1 = sim, 0 = não |
