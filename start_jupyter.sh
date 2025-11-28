#!/bin/bash

echo "🚀 Iniciando containers Docker para Jupyter e Spark..."
echo ""

# Verificar se o Docker está rodando
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker não está rodando!"
    echo "💡 Por favor, inicie o Docker Desktop e tente novamente."
    exit 1
fi

echo "✅ Docker está rodando!"
echo ""

# Parar containers existentes (se houver)
echo "🧹 Parando containers existentes..."
docker compose down 2>/dev/null || docker-compose down 2>/dev/null

# Construir e iniciar os containers
echo "🔨 Construindo e iniciando containers..."
docker compose up -d --build || docker-compose up -d --build

echo ""
echo "⏳ Aguardando containers iniciarem..."
sleep 10

# Verificar status dos containers
echo ""
echo "📊 Status dos containers:"
docker compose ps || docker-compose ps

echo ""
echo "✅ Containers iniciados!"
echo ""
echo "📝 Informações de acesso:"
echo "   🌐 Jupyter Notebook: http://localhost:8888"
echo "   🔑 Token: tavares1234"
echo "   📊 Spark UI: http://localhost:4040"
echo ""
echo "💡 Para ver os logs: docker compose logs -f"
echo "💡 Para parar os containers: docker compose down"
echo ""

