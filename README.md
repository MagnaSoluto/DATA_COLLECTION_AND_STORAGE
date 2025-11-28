# 🧊 Apache Iceberg com PySpark: Data Lakes Modernos e Governança de Dados

Este repositório foi desenvolvido para a disciplina **Data Collection** do MBA em Engenharia de Dados, focando no **Apache Iceberg** - o formato de tabela open-source que revoluciona o gerenciamento de dados em data lakes.

## 🎯 Objetivos da Aula

Demonstrar na prática os recursos avançados do Apache Iceberg através de exemplos hands-on:

- **ACID Transactions**: Garantia de consistência em operações
- **Schema Evolution**: Evolução de esquema sem downtime
- **Time Travel**: Consultas históricas e rollbacks
- **Partition Evolution**: Mudança de estratégias de particionamento
- **Compactação**: Otimização de performance e armazenamento
- **Metadados Ricos**: Governança e monitoramento avançado

## 📚 Conteúdo Programático

### 🔧 **Módulo 1: Fundamentos**
- **001 - Snapshots e TimeTravel**: Versionamento e consultas históricas
- **002 - Particionamento de Dados**: Estratégias de particionamento otimizado
- **003 - Rollbacks**: Reversão de operações e recuperação de dados

### 🚀 **Módulo 2: Operações Avançadas**
- **004 - Incorporando Dados Existentes**: Migração de Parquet para Iceberg
- **005 - Merge com Banco Relacional**: Integração PostgreSQL + Iceberg
- **006 - Evolução de Schema**: Mudanças de estrutura sem downtime

### ⚡ **Módulo 3: Otimização e Governança**
- **007 - Compactação de Dados**: Otimização de arquivos pequenos
- **008 - Uso de Metadados e Catálogo**: Governança e monitoramento

### 🎓 **Exercício Prático Final**
- **exercicio_final.ipynb**: Pipeline completo usando dados reais do ENEM 2023
  - Implementação de data lake para microdados educacionais
  - Versionamento completo de dados do ENEM
  - Schema evolution para evolução de dados educacionais
  - Integração com PostgreSQL para dados transacionais
  - Otimização e análise de performance

## 🏗️ Arquitetura do Ambiente

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Jupyter Lab   │    │   Apache Spark   │    │  PostgreSQL     │
│   (Port 8888)   │◄──►│   + Iceberg      │◄──►│  (Port 2001)    │
│                 │    │   (Port 4040)    │    │  Northwind DB   │
└─────────────────┘    └──────────────────┘    └─────────────────┘
         │                       │                       │
         └───────────────────────┼───────────────────────┘
                                 │
                    ┌─────────────────────┐
                    │   Docker Network    │
                    │  (172.16.241.0/24)  │
                    └─────────────────────┘
```

## 📂 Estrutura do Projeto

```
iceberg-pyspark-mba/
├── 📁 notebooks/                    # Notebooks da aula
│   ├── 000 - AnaliseDatasetENEM.ipynb  # Análise inicial do dataset ENEM
│   ├── 001 - Snapshots e TimeTravel.ipynb
│   ├── 002 - ParticaoDados.ipynb
│   ├── 003 - Rollbacks.ipynb
│   ├── 004 - IncorporandoDadosExistentes.ipynb
│   ├── 005 - FazendoMergeBancoRelacional.ipynb
│   ├── 006 - EvolucaoSchema.ipynb
│   ├── 007 - CompactacaoDados.ipynb
│   ├── 008 - UsoMetadadosCatalgo.ipynb
│   └── exercicio_final.ipynb        # ⭐ Exercício prático completo (ENEM 2023)
├── 📁 data/                         # Datasets
│   └── MICRODADOS_ENEM_2023.parquet # Dataset principal (317 MB - não commitado)
├── 📁 db/                           # Scripts de banco de dados
│   └── northwind.sql                # Schema PostgreSQL (Northwind)
├── 🐳 docker-compose.yml           # Orquestração dos serviços
├── 🐳 Dockerfile                    # Imagem customizada com Spark + Iceberg
├── 🚀 start_jupyter.sh              # Script auxiliar para iniciar ambiente
├── 📋 exercicio.md                  # Descrição do exercício prático
├── 📖 README.md                      # Este arquivo
└── 📄 LICENSE                       # Licença MIT
```

## 🚀 Setup e Execução

### Pré-requisitos
- [Docker](https://docs.docker.com/get-docker/) 20.10+
- [Docker Compose](https://docs.docker.com/compose/install/) 2.0+ (ou `docker compose` integrado)
- 8GB RAM disponível
- 10GB espaço em disco

### 🔥 Início Rápido

#### Opção 1: Usando o script auxiliar (Recomendado)

```bash
# Clone o repositório
git clone git@github.com:MagnaSoluto/DATA_COLLECTION_AND_STORAGE.git
cd DATA_COLLECTION_AND_STORAGE

# Torne o script executável (se necessário)
chmod +x start_jupyter.sh

# Execute o script
./start_jupyter.sh
```

O script irá:
- Verificar se o Docker está rodando
- Parar containers existentes
- Construir e iniciar os containers
- Exibir informações de acesso

#### Opção 2: Usando Docker Compose diretamente

```bash
# Clone o repositório
git clone git@github.com:MagnaSoluto/DATA_COLLECTION_AND_STORAGE.git
cd DATA_COLLECTION_AND_STORAGE

# Inicie o ambiente
docker compose up -d --build
```

### 📝 Acessos

Após iniciar os containers:

1. **Jupyter Lab**:
   ```
   URL: http://localhost:8888
   Token: tavares1234
   ```

2. **Spark UI** (opcional, para monitoramento):
   ```
   URL: http://localhost:4040
   ```

3. **PostgreSQL** (para exercícios de integração):
   ```
   Host: localhost
   Port: 2001
   Database: northwind
   User: postgres
   Password: postgres
   ```

### 📊 Dataset ENEM 2023

O exercício prático (`exercicio_final.ipynb`) utiliza o dataset **MICRODADOS_ENEM_2023.parquet** que deve estar na pasta `data/`.

**⚠️ Importante**: O arquivo não está commitado no repositório por exceder o limite do GitHub (317 MB). Você precisa:

1. Baixar o arquivo do [portal do INEP](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enem)
2. Colocar o arquivo em `data/MICRODADOS_ENEM_2023.parquet`
3. Ou usar uma amostra menor do dataset para testes

### 🛑 Parar o ambiente

```bash
# Usando Docker Compose
docker compose down

# Ou usando o script (se adicionar funcionalidade de parar)
docker compose down
```

### 🔍 Ver logs dos containers

```bash
# Logs de todos os serviços
docker compose logs -f

# Logs apenas do Jupyter/Spark
docker compose logs -f pyspark-aula

# Logs apenas do PostgreSQL
docker compose logs -f postgres_erp
```

## 🎓 Roteiro de Estudos

### **Parte 1: Conceitos Fundamentais (45 min)**
1. Execute `001 - Snapshots e TimeTravel.ipynb`
   - Entenda o conceito de snapshots
   - Pratique consultas time travel
   
2. Execute `002 - ParticaoDados.ipynb`
   - Aprenda estratégias de particionamento
   - Compare performance com/sem partições

3. Execute `003 - Rollbacks.ipynb`
   - Pratique operações de rollback
   - Entenda recuperação de dados

### **Parte 2: Operações Avançadas (60 min)**
4. Execute `004 - IncorporandoDadosExistentes.ipynb`
   - Migre dados Parquet para Iceberg
   - Compare funcionalidades

5. Execute `005 - FazendoMergeBancoRelacional.ipynb`
   - Integre PostgreSQL com Iceberg
   - Pratique operações MERGE

6. Execute `006 - EvolucaoSchema.ipynb`
   - Evolua schemas sem downtime
   - Teste compatibilidade retroativa

### **Parte 3: Otimização e Governança (45 min)**
7. Execute `007 - CompactacaoDados.ipynb`
   - Otimize arquivos pequenos
   - Monitore performance

8. Execute `008 - UsoMetadadosCatalgo.ipynb`
   - Explore metadados ricos
   - Implemente governança

### **Parte 4: Exercício Prático Completo (90 min)**
9. Execute `exercicio_final.ipynb` ⭐
   - **Cenário**: Implementar data lake para microdados do ENEM 2023
   - **Objetivo**: Aplicar todos os conceitos aprendidos em um pipeline completo
   - **Dataset**: MICRODADOS_ENEM_2023.parquet (dados reais do INEP)
   - **Tarefas**:
     - Setup do ambiente Spark com Iceberg
     - Criação de tabela particionada
     - Versionamento e time travel
     - Schema evolution
     - Operações ACID e MERGE
     - Otimização e compactação
     - Integração com PostgreSQL
     - Análise de metadados

## 🔧 Tecnologias Utilizadas

| Tecnologia | Versão | Propósito |
|------------|--------|-----------|
| **Apache Spark** | 3.3.0 | Engine de processamento |
| **Apache Iceberg** | 1.6.1 | Formato de tabela |
| **PostgreSQL** | 14.19 | Banco relacional |
| **Python** | 3.11 | Linguagem principal |
| **Jupyter Lab** | Latest | Ambiente de desenvolvimento |
| **Docker** | 20.10+ | Containerização |

## 📦 Dependências

As dependências são gerenciadas automaticamente pelo Dockerfile. Os principais pacotes Python instalados são:

- `pandas` - Manipulação de dados
- `matplotlib` - Visualização
- `findspark` - Integração Spark/Python

As bibliotecas Java (Spark, Iceberg, PostgreSQL JDBC) são baixadas e configuradas automaticamente durante o build da imagem Docker.

## 🎯 Diferenciais do Apache Iceberg

### ✅ **Vantagens sobre Formatos Tradicionais**

| Recurso | Parquet/ORC | **Apache Iceberg** |
|---------|-------------|-------------------|
| ACID Transactions | ❌ | ✅ |
| Schema Evolution | ❌ | ✅ |
| Time Travel | ❌ | ✅ |
| Rollbacks | ❌ | ✅ |
| Partition Evolution | ❌ | ✅ |
| Hidden Partitioning | ❌ | ✅ |
| Metadados Ricos | ❌ | ✅ |

### 🚀 **Casos de Uso Empresariais**
- **Data Warehousing**: Substituição de soluções proprietárias
- **Data Lakes**: Governança e qualidade de dados
- **Analytics**: Consultas históricas e auditoria
- **Machine Learning**: Datasets versionados e reproduzíveis
- **Compliance**: Rastreabilidade e auditoria completa
- **Dados Educacionais**: Versionamento de microdados do ENEM para análises históricas

## 🐛 Troubleshooting

### Problema: Container não inicia
```bash
# Verifique os logs
docker compose logs pyspark-aula

# Verifique se as portas estão disponíveis
lsof -i :8888
lsof -i :4040
```

### Problema: Erro ao ler arquivo Parquet
- Verifique se o arquivo `data/MICRODADOS_ENEM_2023.parquet` existe
- Verifique permissões: `ls -la data/`
- Verifique se o volume está montado corretamente no container

### Problema: Erro de conexão com PostgreSQL
```bash
# Verifique se o container está rodando
docker compose ps

# Teste a conexão
docker compose exec postgres_erp psql -U postgres -d northwind
```

### Problema: Memória insuficiente
- Aumente a memória do Docker Desktop
- Ajuste `SPARK_DRIVER_MEMORY` e `SPARK_EXECUTOR_MEMORY` no `docker-compose.yml`

## 📝 Notas Importantes

1. **Dataset ENEM**: O arquivo `MICRODADOS_ENEM_2023.parquet` não está no repositório devido ao tamanho (317 MB). Você precisa baixá-lo separadamente.

2. **Warehouse**: Os dados do Iceberg são armazenados em `/home/tavares/warehouse` dentro do container. Este diretório não é persistido entre execuções (a menos que você adicione um volume).

3. **PostgreSQL**: O banco Northwind é inicializado automaticamente a partir do script `db/northwind.sql` na primeira execução.

4. **Token Jupyter**: O token padrão é `tavares1234`. Para segurança em produção, altere no `docker-compose.yml`.

## 🤝 Contribuições

Este material foi desenvolvido para fins educacionais. Sugestões e melhorias são bem-vindas através de issues e pull requests.

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 📞 Suporte

Para dúvidas sobre o conteúdo da aula:
- Abra uma [issue](https://github.com/MagnaSoluto/DATA_COLLECTION_AND_STORAGE/issues)
- Entre em contato durante a aula

---

**🎓 MBA Engenharia de Dados - Data Collection**  
*Transformando dados em valor através do Apache Iceberg*
