# Módulo 2: Bases de Datos Vectoriales

## 🎯 Objetivos del módulo

Al finalizar este módulo, comprenderás:

- ✅ Qué son las bases de datos vectoriales y por qué son necesarias
- ✅ Diferentes tipos de índices vectoriales (HNSW, IVF, Product Quantization)
- ✅ Comparativa de soluciones populares (Pinecone, Weaviate, Qdrant, ChromaDB, FAISS)
- ✅ Cómo implementar búsqueda vectorial eficiente
- ✅ Trade-offs entre precisión, velocidad y costos
- ✅ Cuándo usar cada solución

---

## 📖 ¿Qué son las Bases de Datos Vectoriales?

Las **vector databases** son sistemas de almacenamiento optimizados para guardar, indexar y buscar **vectores de alta dimensionalidad** (embeddings) de forma eficiente.

### El Problema de Escala

**Búsqueda Naive** (fuerza bruta):
```python
# Para encontrar los K vectores más similares:
# 1. Calcular similitud con TODOS los vectores
# 2. Ordenar resultados
# 3. Retornar top-K

# Complejidad: O(n * d) donde n = documentos, d = dimensiones
# Con 1 millón de docs de 768 dims = 768 millones de operaciones!
```

**Con Vector Database**:
```python
# Usa índices especializados
# Complejidad: O(log n) o incluso O(1) en algunos casos
# 1 millón de docs = ~20 comparaciones con HNSW!
```

### ¿Por qué no usar bases de datos tradicionales?

| Característica | BD Tradicional (SQL/NoSQL) | Vector Database |
|----------------|---------------------------|-----------------|
| **Búsqueda** | Exacta (WHERE id = 123) | Similitud (k-NN) |
| **Índices** | B-tree, Hash | HNSW, IVF, PQ |
| **Complejidad** | O(log n) para búsqueda exacta | O(log n) para k-NN aproximado |
| **Optimización** | Transacciones, ACID | Velocidad de búsqueda vectorial |
| **Escalabilidad** | Vertical | Horizontal |

---

## 🔍 Algoritmos de Índices Vectoriales

### 1. **HNSW** (Hierarchical Navigable Small World) ⭐ Más popular

**Cómo funciona**:
- Construye un grafo de múltiples niveles
- Los nodos cercanos en el espacio vectorial están conectados
- Navega desde el nivel superior (menos denso) al inferior (más denso)

```
Nivel 2:  A -------- D
           \         /
Nivel 1:   A - B - C - D
           |   |   |   |
Nivel 0:   A-B-B'-C-C'-D-E-F
```

**Ventajas**:
- ⚡ Muy rápido para búsqueda (O(log n))
- 🎯 Alta precisión (recall >95%)
- 📈 Escala bien hasta decenas de millones de vectores

**Desventajas**:
- 💾 Uso alto de memoria (todo el índice en RAM)
- 🔨 Construcción lenta del índice
- ❌ No es fácil de distribuir

**Cuándo usar**:
- Dataset cabe en memoria
- Prioridad: velocidad de búsqueda
- Escala: hasta ~10M de vectores por nodo

### 2. **IVF** (Inverted File Index)

**Cómo funciona**:
- Divide el espacio vectorial en clusters (usando k-means)
- Cada vector se asigna al cluster más cercano
- Búsqueda solo en clusters relevantes

```
Clusters:
┌─────────┐  ┌─────────┐  ┌─────────┐
│ Sport   │  │ Tech    │  │ Food    │
│ • • •   │  │ • • •   │  │ • • •   │
│ • • •   │  │ • • •   │  │ • • •   │
└─────────┘  └─────────┘  └─────────┘

Query → Solo buscar en 1-2 clusters más cercanos
```

**Ventajas**:
- 💾 Menor uso de memoria que HNSW
- 🚀 Rápido en datasets muy grandes
- 📦 Fácil de distribuir (sharding por cluster)

**Desventajas**:
- 🎯 Menor recall que HNSW
- 🔧 Requiere tuning (número de clusters, probes)
- ⚠️ Búsqueda puede fallar si query está entre clusters

**Cuándo usar**:
- Datasets muy grandes (>10M vectores)
- Memoria limitada
- Recall del 85-90% es aceptable

### 3. **Product Quantization (PQ)**

**Cómo funciona**:
- Comprime vectores dividiendo dimensiones en sub-vectores
- Cuantiza cada sub-vector a códigos
- Reduce memoria 8-64x

```
Vector original: [0.23, -0.45, 0.78, ..., 0.12]  (768 dims = 3KB)
                          ↓
Sub-vectores:    [0.23, -0.45] [0.78, 0.12] ...
                          ↓
Cuantizados:     código_23     código_147   ...  (~48 bytes)
```

**Ventajas**:
- 💾 Compresión extrema (8-64x)
- 📈 Permite datasets masivos en memoria
- 💰 Reduce costos de storage

**Desventajas**:
- 🎯 Pérdida de precisión por compresión
- 🐢 Búsqueda más lenta que HNSW
- 🔧 Difícil de configurar

**Cuándo usar**:
- Datasets masivos (>100M vectores)
- Memoria muy limitada
- Dispuesto a sacrificar 5-10% de recall

### 4. **Flat (Brute Force)**

**Cómo funciona**:
- Compara query con TODOS los vectores
- Sin índice, búsqueda exhaustiva

**Ventajas**:
- 🎯 100% de recall (exacto)
- 🔧 Cero configuración
- 📝 Simple de implementar

**Desventajas**:
- 🐌 Muy lento en datasets grandes
- ❌ No escala más allá de ~10K vectores

**Cuándo usar**:
- Datasets pequeños (<10K)
- Cuando necesitas recall perfecto
- Prototipado rápido

---

## 🛠️ Comparativa de Soluciones

### Landscape de Vector Databases

```
         Managed (Cloud)          Self-hosted (Open Source)
┌──────────────────────┐       ┌──────────────────────┐
│  • Pinecone          │       │  • Weaviate          │
│  • Qdrant Cloud      │       │  • Qdrant            │
│  • Zilliz (Milvus)   │       │  • Milvus            │
│  • Vespa Cloud       │       │  • ChromaDB          │
└──────────────────────┘       │  • FAISS             │
                               │  • Hnswlib           │
                               └──────────────────────┘
```

### 1. **Pinecone** (Managed Cloud)

```python
import pinecone

# Inicializar
pinecone.init(api_key="tu-api-key")

# Crear índice
index = pinecone.Index("mi-indice")

# Insertar vectores
index.upsert(vectors=[
    ("id1", [0.1, 0.2, 0.3, ...], {"metadata": "value"}),
    ("id2", [0.4, 0.5, 0.6, ...], {"metadata": "value2"})
])

# Buscar
results = index.query(
    vector=[0.1, 0.2, 0.3, ...],
    top_k=10,
    include_metadata=True
)
```

**Pros**:
- ✅ Managed (sin ops)
- ✅ Escala automática
- ✅ Muy rápido
- ✅ Excelente DX

**Cons**:
- ❌ Más caro
- ❌ Vendor lock-in
- ❌ Menos control

**Precio**: ~$70/mes (100K vectores 768d) + queries

**Cuándo usar**: Startups, necesitas lanzar rápido, no quieres gestionar infra

### 2. **Weaviate** (Open Source + Cloud)

```python
import weaviate

client = weaviate.Client("http://localhost:8080")

# Crear schema
schema = {
    "class": "Document",
    "vectorizer": "text2vec-openai",
    "properties": [
        {"name": "content", "dataType": ["text"]},
        {"name": "metadata", "dataType": ["string"]}
    ]
}
client.schema.create_class(schema)

# Insertar
client.data_object.create(
    {"content": "RAG es muy útil"},
    "Document"
)

# Buscar
result = client.query.get("Document", ["content"])\
    .with_near_text({"concepts": ["sistemas RAG"]})\
    .with_limit(10)\
    .do()
```

**Pros**:
- ✅ Open source + managed option
- ✅ Integrado con modelos de embeddings
- ✅ GraphQL API
- ✅ Schemas estructurados
- ✅ Hybrid search nativo

**Cons**:
- 🤔 Más complejo que otros
- 🤔 Requiere más recursos

**Precio**: Gratis (self-hosted) o desde $25/mes (cloud)

**Cuándo usar**: Necesitas schemas complejos, hybrid search, GraphQL

### 3. **Qdrant** (Open Source + Cloud)

```python
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams

client = QdrantClient("localhost", port=6333)

# Crear colección
client.create_collection(
    collection_name="mi_coleccion",
    vectors_config=VectorParams(size=768, distance=Distance.COSINE)
)

# Insertar
client.upsert(
    collection_name="mi_coleccion",
    points=[
        {"id": 1, "vector": [0.1, 0.2, ...], "payload": {"text": "doc1"}},
        {"id": 2, "vector": [0.3, 0.4, ...], "payload": {"text": "doc2"}}
    ]
)

# Buscar
results = client.search(
    collection_name="mi_coleccion",
    query_vector=[0.1, 0.2, ...],
    limit=10
)
```

**Pros**:
- ✅ Muy rápido
- ✅ Fácil de usar
- ✅ Excelente documentación
- ✅ Filtros avanzados
- ✅ Rust (seguro y rápido)

**Cons**:
- 🤔 Comunidad más pequeña que otros

**Precio**: Gratis (self-hosted) o desde $25/mes (cloud)

**Cuándo usar**: Balance entre facilidad y performance, filtros complejos

### 4. **ChromaDB** (Open Source)

```python
import chromadb

client = chromadb.Client()

# Crear colección
collection = client.create_collection("mi_coleccion")

# Insertar (puede calcular embeddings automáticamente)
collection.add(
    documents=["RAG es útil", "Los embeddings son vectores"],
    metadatas=[{"source": "doc1"}, {"source": "doc2"}],
    ids=["id1", "id2"]
)

# Buscar
results = collection.query(
    query_texts=["¿Qué es RAG?"],
    n_results=10
)
```

**Pros**:
- ✅ Súper simple
- ✅ Cálculo de embeddings integrado
- ✅ Perfecto para prototipos
- ✅ Python-first

**Cons**:
- ⚠️ No tan maduro para producción
- ⚠️ Menor performance en escala

**Precio**: Gratis

**Cuándo usar**: Prototipado, desarrollo local, proyectos pequeños

### 5. **FAISS** (Library, no Database)

```python
import faiss
import numpy as np

# Crear índice
dimension = 768
index = faiss.IndexFlatL2(dimension)  # Brute force
# O para HNSW:
# index = faiss.IndexHNSWFlat(dimension, 32)

# Insertar vectores
vectors = np.random.random((10000, dimension)).astype('float32')
index.add(vectors)

# Buscar
query = np.random.random((1, dimension)).astype('float32')
distances, indices = index.search(query, k=10)
```

**Pros**:
- ✅ Extremadamente rápido
- ✅ Librería de Meta AI (battle-tested)
- ✅ Múltiples tipos de índices
- ✅ GPU support

**Cons**:
- ❌ No es una BD (solo índice en memoria)
- ❌ No persistencia nativa
- ❌ No metadata
- ❌ Requiere más código propio

**Precio**: Gratis

**Cuándo usar**: Máximo control, ya tienes infra, solo necesitas el índice

---

## 📊 Tabla Comparativa Completa

| Característica | Pinecone | Weaviate | Qdrant | ChromaDB | FAISS |
|----------------|----------|----------|--------|----------|-------|
| **Tipo** | Managed | Hybrid | Hybrid | Self | Library |
| **Facilidad** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐ |
| **Performance** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Escalabilidad** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| **Costo** | $$$ | $ | $ | Gratis | Gratis |
| **Metadata** | ✅ | ✅ | ✅ | ✅ | ❌ |
| **Filtros** | ✅ | ✅ | ⭐⭐⭐ | ✅ | ❌ |
| **Hybrid Search** | ❌ | ✅ | ✅ | ❌ | ❌ |
| **Self-hosted** | ❌ | ✅ | ✅ | ✅ | ✅ |

---

## 🎯 Guía de Decisión

### Para Prototipado Rápido
```
ChromaDB → Simple, funciona out-of-the-box
```

### Para Producción (Startup)
```
¿Quieres gestionar infra?
├─ No  → Pinecone o Qdrant Cloud
└─ Sí  → Qdrant o Weaviate self-hosted
```

### Para Producción (Empresa)
```
¿Necesitas hybrid search?
├─ Sí  → Weaviate
└─ No  → Qdrant (mejor performance) o Pinecone (menos ops)
```

### Para Máximo Control/Customización
```
FAISS + Tu propia capa de persistencia
```

---

## 💡 Mejores Prácticas

### 1. ✅ Usa Metadata para Filtrado

```python
# ❌ Mal: Buscar en todos los vectores
results = index.query(vector, top_k=10)

# ✅ Bien: Filtrar primero por metadata
results = index.query(
    vector,
    top_k=10,
    filter={"category": "tecnologia", "date": {"$gte": "2024-01-01"}}
)
```

### 2. ✅ Monitorea Latencia vs Recall

```python
# Trade-off entre velocidad y precisión
# HNSW: ef_search parámetro
index = faiss.IndexHNSWFlat(d, M)
index.hnsw.efSearch = 64  # Mayor = más precisión, más lento
```

### 3. ✅ Batch Inserts

```python
# ❌ Mal: Insertar uno por uno
for vec in vectors:
    index.insert(vec)

# ✅ Bien: Batch insert
index.insert_many(vectors, batch_size=100)
```

### 4. ✅ Considera Sharding para Escala

```python
# Divide por categoría o fecha
indices = {
    "tech": create_index("tech"),
    "health": create_index("health"),
    "finance": create_index("finance")
}

# Buscar solo en el índice relevante
results = indices[category].query(vector)
```

---

## 🧪 Ejemplo Práctico

Ver: [ejemplos/comparacion_vector_dbs.py](./ejemplos/comparacion_vector_dbs.py)

---

## 📚 Recursos Adicionales

Ver: [recursos.md](./recursos.md) para benchmarks, papers y tutoriales.

---

## 🎓 Resumen del Módulo

Has aprendido:

✅ Por qué necesitamos vector databases (escala y eficiencia)
✅ Diferentes índices: HNSW (rápido), IVF (escalable), PQ (memoria-eficiente)
✅ Soluciones populares y sus trade-offs
✅ Cómo elegir la solución correcta para tu caso
✅ Mejores prácticas de implementación

---

**[← Módulo 1: Embeddings](../01-embeddings/)** | **[Siguiente: Módulo 3 - Chunking →](../03-chunking/)**
