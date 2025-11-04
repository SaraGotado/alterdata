#  Documentação Técnica – Case de Modernização de Dados em E-commerce (AWS + Databricks)

##  1. Introdução

Este documento descreve a solução arquitetural desenvolvida para o case de **modernização de dados de um e-commerce**.

A proposta adota uma abordagem de **Data Lakehouse na AWS**, estruturada em camadas **Bronze**, **Silver** e **Gold**, com foco em **escalabilidade**, **governança** e **consumo analítico eficiente** via **Athena**, **Redshift** e **QuickSight**.

### Escopo
- Ingestão de múltiplas fontes (MySQL, arquivos CSV/XLSX de fornecedores e eventos em tempo real);
- Transformação e orquestração dos dados com **Databricks** e **Delta Live Tables (DLT)**;
- Garantia de **governança, linhagem e segurança**;
- Entrega de dados confiáveis para uso em análises e dashboards de BI.

---

##  2. Objetivos e Contexto

- Centralizar dados operacionais e de fornecedores em um único **Lakehouse**;
- Garantir **qualidade, rastreabilidade e histórico de versões**;
- Disponibilizar dados analíticos consistentes para **squads de negócio**;
- Reduzir tempo de análise e habilitar **escalabilidade para novos domínios de dados**.

---

##  3. Arquitetura da Solução
- Está anexada no projeto.

### 3.1 Ingestão

#### • Banco MySQL de aplicações
- Captura via **CDC (Change Data Capture)** utilizando **AWS DMS**, garantindo baixa latência.  
- Alternativa: uso do **Fivetran** integrado ao **Databricks** para ingestão *near real-time*.

#### • Arquivos CSV/XLSX de fornecedores
- Transferência via **AWS DataSync**;
- Armazenados inicialmente em **Landing Zone (S3)** antes do processamento.

#### • Eventos em tempo real (logs e navegação)
- Captura com **Kinesis Data Streams/Firehose**;
- Processamento em **Databricks Structured Streaming**, direcionando dados para **Bronze** ou **Silver**, conforme necessidade do negócio.

---

### 3.2 Camadas do Lakehouse (Medallion Architecture)

| Camada | Descrição |
|:-------|:-----------|
| **Bronze (Raw Data)** | Armazena dados crus, imutáveis, exatamente como chegam. Usada para auditoria e reprocessamento. |
| **Silver (Refinada)** | Realiza limpeza, padronização de schemas, deduplicação e junções consistentes. |
| **Gold (Analítica)** | Contém dados prontos para análise, estruturados em fatos, dimensões e métricas. |

---

### 3.3 Transformação e Orquestração

- **Databricks (Spark):** motor de processamento para *batch* e *streaming*;
- **Delta Live Tables (DLT):** pipelines declarativos com controles de qualidade;
- **Auto Loader:** ingestão incremental e detecção de novos arquivos no S3;
- **Jobs e Workflows (Databricks):** agendamento e dependências, com integração ao **GitHub** para versionamento.

---

### 3.4 Governança e Segurança

- **Unity Catalog:** catálogo unificado, controle de acesso baseado em grupos/perfis, trilhas de auditoria e mascaramento de dados;
- **Glue Data Catalog:** exposição das tabelas para consumo no **Athena** e **Redshift**;
- **Lake Formation:** gerenciamento de permissões centralizado;
- **Segurança:** criptografia **KMS**, **VPC Endpoints**, **IAM Roles/Policies** e auditoria com **CloudTrail**.

---

### 3.5 Consumo Analítico

- **AWS Athena:** consultas *serverless* e ad-hoc diretamente no S3;
- **AWS Redshift / Spectrum:** workloads de BI críticos com alta performance e leitura direta no S3/Delta;
- **Amazon QuickSight:** visualização e dashboards conectados nativamente ao Glue/Athena/Redshift.

---

## 4. ETL Desenvolvido

Um script em **Python** foi implementado para simular a ingestão e transformação dos dados, utilizando como fonte o arquivo **`e-commerce-desafio-de-dados.xlsx`**.

### 4.1 Fontes Utilizadas
- Clientes  
- Modelos  
- Produtos  
- Compras  

### 4.2 Processamento
- Realização de *joins* entre tabelas;  
- Padronização de *schemas*;  
- Criação de colunas derivadas (ano-mês, valor total);  
- Tratamento de nulos e normalização de casas decimais;  
- Padronização de nomenclatura na camada **Gold**.

### 4.3 Relatórios Gerados
1. **Compras por cliente:** quantidade de compras por cliente;  
2. **Produto mais vendido:** ranking por quantidade;  
3. **Marca mais vendida:** ranking por fabricante;  
4. **Valor mensal agregado:** por modelo e produto.

### 4.4 Saída
- **Camada Silver:** arquivos intermediários organizados (.txt);  
- **Camada Gold:** dados finais tratados e prontos para consumo analítico.

---

## 5. Considerações Finais

A arquitetura proposta fornece um ambiente **moderno e escalável** para **ingestão, processamento e consumo de dados de e-commerce**.

### Principais Benefícios
- Consolidação de múltiplas fontes em um **Data Lakehouse unificado**;  
- Redução no tempo de análise e aumento da **confiabilidade dos dados**;  
- **Governança centralizada** com segurança corporativa;  
- Entrega de dados confiáveis e prontos para uso em **ferramentas de BI**.

---

**Autor:** Sara Gotado
**Stack:** AWS | Databricks | Delta Lake | Redshift | QuickSight | Python  
