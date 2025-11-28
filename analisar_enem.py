#!/usr/bin/env python3
"""
Script temporário para analisar a estrutura do dataset ENEM 2023
"""
import os
os.environ["JAVA_HOME"] = "/usr/lib/jvm/java-8-openjdk-arm64"
os.environ["SPARK_HOME"] = "/opt/spark-3.3.0-bin-hadoop3"

import findspark
findspark.init('/opt/spark-3.3.0-bin-hadoop3')

from pyspark.sql import SparkSession

# Configurar Spark
spark = SparkSession.builder \
    .appName("AnalisarENEM") \
    .config("spark.sql.extensions", "org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions") \
    .config("spark.sql.catalog.hadoop_catalog", "org.apache.iceberg.spark.SparkCatalog") \
    .config("spark.sql.catalog.hadoop_catalog.type", "hadoop") \
    .config("spark.sql.catalog.hadoop_catalog.warehouse", "/home/tavares/warehouse") \
    .getOrCreate()

# Ler o arquivo parquet
print("=" * 80)
print("ANÁLISE DO DATASET ENEM 2023")
print("=" * 80)

df = spark.read.parquet("data/MICRODADOS_ENEM_2023.parquet")

print(f"\n📊 Total de registros: {df.count():,}")
print(f"📊 Total de colunas: {len(df.columns)}")

print("\n📋 Colunas do dataset:")
for i, col_name in enumerate(df.columns, 1):
    print(f"  {i:3d}. {col_name}")

print("\n📋 Schema do dataset:")
df.printSchema()

print("\n📋 Amostra dos dados (primeiras 3 linhas):")
df.show(3, truncate=False)

print("\n📊 Estatísticas básicas:")
print(f"  - Total de linhas: {df.count():,}")
print(f"  - Total de colunas: {len(df.columns)}")

# Verificar se há colunas de data
date_cols = [field.name for field in df.schema.fields if 'date' in str(field.dataType).lower() or 'timestamp' in str(field.dataType).lower()]
if date_cols:
    print(f"\n📅 Colunas de data/timestamp encontradas: {date_cols}")
else:
    print("\n⚠️ Nenhuma coluna de data/timestamp encontrada")

# Verificar colunas numéricas
numeric_cols = [field.name for field in df.schema.fields if field.dataType in ['int', 'bigint', 'double', 'float', 'decimal']]
if numeric_cols:
    print(f"\n🔢 Colunas numéricas encontradas: {numeric_cols[:10]}...")  # Mostrar apenas as primeiras 10

spark.stop()

