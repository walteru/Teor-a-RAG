# Módulo 4: Técnicas de Retrieval

## 🎯 Objetivos del módulo

Al finalizar este módulo, comprenderás:

- ✅ Dense vs Sparse retrieval
- ✅ Hybrid search y cuándo usarlo
- ✅ Re-ranking para mejorar resultados
- ✅ Query transformation y expansion
- ✅ Filtros y post-processing
- ✅ Estrategias avanzadas (HyDE, Multi-query, etc.)

---

## 📖 Tipos de Retrieval

### 1. **Dense Retrieval** (Basado en Embeddings)

**Cómo funciona**: Usa vectores densos (embeddings) para encontrar similitud semántica

```python
query_embedding = model.encode("¿Qué es RAG?")
doc_embeddings = model.encode(documents)
scores = cosine_similarity(query_embedding, doc_embeddings)
```

**Ventajas**:
- ✅ Encuentra resultados semánticamente similares
- ✅ Funciona con sinónimos y paráfrasis
- ✅ Bueno para queries conceptuales

**Desventajas**:
- ❌ Puede fallar en búsquedas exactas (nombres, códigos)
- ❌ Requiere entrenamiento de modelos de embeddings

### 2. **Sparse Retrieval** (Basado en Keywords)

**Cómo funciona**: Usa algoritmos como BM25 o TF-IDF basados en coincidencia de términos

```python
from rank_bm25 import BM25Okapi

# Tokenizar documentos
tokenized_docs = [doc.split() for doc in documents]

# Crear índice BM25
bm25 = BM25Okapi(tokenized_docs)

# Buscar
query_tokens = "sistema RAG".split()
scores = bm25.get_scores(query_tokens)
```

**Ventajas**:
- ✅ Excelente para búsquedas exactas
- ✅ No requiere embeddings (más rápido)
- ✅ Bueno para keywords específicos (nombres, códigos, IDs)

**Desventajas**:
- ❌ No entiende sinonimia
- ❌ Requiere coincidencia exacta de términos

### 3. **Hybrid Search** ⭐ Mejor de ambos mundos

**Cómo funciona**: Combina dense + sparse y fusiona los resultados

```python
def hybrid_search(query, alpha=0.5):
    # Dense retrieval
    dense_results = vector_db.search(embed(query), top_k=20)
    dense_scores = normalize_scores(dense_results)

    # Sparse retrieval
    sparse_results = bm25.search(query, top_k=20)
    sparse_scores = normalize_scores(sparse_results)

    # Fusionar scores
    final_scores = {}
    for doc_id in set(dense_scores.keys()) | set(sparse_scores.keys()):
        dense_score = dense_scores.get(doc_id, 0)
        sparse_score = sparse_scores.get(doc_id, 0)
        final_scores[doc_id] = alpha * dense_score + (1 - alpha) * sparse_score

    # Ordenar y retornar top-k
    return sorted(final_scores.items(), key=lambda x: x[1], reverse=True)[:10]
```

**Cuándo usar cada uno**:

| Query Type | Mejor Estrategia | Ejemplo |
|------------|------------------|---------|
| Conceptual | Dense | "¿Cómo mejorar performance de RAG?" |
| Exacta | Sparse | "Error code E4523" |
| Mixta | Hybrid | "Python error handling best practices" |

---

## 🔄 Re-ranking

El **re-ranking** toma los resultados del retrieval inicial y los reordena usando modelos más sofisticados.

### Pipeline Típico

```
Query → Retrieval (100 docs) → Re-ranking (top 10) → LLM
        ⚡ Rápido             🎯 Preciso             💰 Costoso
```

### Modelos de Re-ranking

#### 1. Cross-Encoder (Más preciso)

```python
from sentence_transformers import CrossEncoder

# Modelo de re-ranking
reranker = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')

# Retrieval inicial
initial_results = vector_db.search(query, top_k=100)

# Re-ranking
pairs = [[query, doc['text']] for doc in initial_results]
scores = reranker.predict(pairs)

# Ordenar por nuevo score
reranked = sorted(zip(initial_results, scores), key=lambda x: x[1], reverse=True)
top_10 = reranked[:10]
```

**Ventajas**:
- 🎯 Mucho más preciso que embeddings
- 🎯 Considera query y documento juntos

**Desventajas**:
- 🐌 Más lento (procesa cada par query-doc)
- 💰 Solo para re-ranking, no para retrieval inicial

#### 2. Cohere Rerank API

```python
import cohere

co = cohere.Client('tu-api-key')

results = co.rerank(
    model='rerank-english-v2.0',
    query=query,
    documents=[doc['text'] for doc in initial_results],
    top_n=10
)

# Retorna documentos reordenados
for result in results:
    print(f"Score: {result.relevance_score}")
    print(f"Doc: {result.document['text']}")
```

### Cuándo usar Re-ranking

✅ **Úsalo cuando**:
- Necesitas máxima precisión
- El costo de falsos positivos es alto (legal, médico)
- Tienes presupuesto para el compute extra

❌ **Omítelo cuando**:
- Latencia es crítica (< 100ms)
- Retrieval inicial ya es suficientemente bueno
- Presupuesto limitado

---

## 🔍 Query Transformation

### 1. **Query Expansion**

Expande la query con términos relacionados:

```python
# Original
query = "RAG systems"

# Expandida
expanded = "RAG systems retrieval augmented generation vector search embeddings"

# Usando LLM
expanded = llm.complete(f"Expand this query with related terms: {query}")
```

### 2. **Query Rewriting**

Reformula la query para mejor retrieval:

```python
# Original (vaga)
query = "¿Cómo funciona?"

# Reescrita (específica)
rewritten = llm.complete(f"""
Rewrite this query to be more specific and searchable:
Query: {query}
Context: User is asking about RAG systems
Rewritten:
""")
# → "¿Cómo funciona la arquitectura de sistemas RAG?"
```

### 3. **HyDE** (Hypothetical Document Embeddings)

Genera un documento hipotético que respondería la query:

```python
# Query
query = "¿Cuáles son las ventajas de RAG?"

# Generar documento hipotético
hypothetical_doc = llm.complete(f"""
Write a paragraph that answers this question:
{query}
""")
# → "RAG ofrece varias ventajas: 1) Información actualizada..."

# Buscar usando el documento hipotético
results = vector_db.search(embed(hypothetical_doc), top_k=10)
```

**Por qué funciona**: El documento hipotético está en el mismo "espacio" que los documentos reales.

### 4. **Multi-Query Retrieval**

Genera múltiples versiones de la query:

```python
queries = llm.complete(f"""
Generate 3 different ways to ask this question:
{original_query}
""").split('\n')

# Buscar con cada query
all_results = []
for q in queries:
    results = vector_db.search(embed(q), top_k=5)
    all_results.extend(results)

# Deduplicar y reordenar
final_results = deduplicate_and_rank(all_results)
```

---

## 🎯 Filtrado y Post-processing

### Filtros por Metadata

```python
# Filtrar antes de búsqueda vectorial
results = vector_db.search(
    query_vector,
    filter={
        'date': {'$gte': '2024-01-01'},
        'category': 'tecnología',
        'language': 'es'
    },
    top_k=10
)
```

### Diversity Filtering

Evita resultados redundantes:

```python
def diversify_results(results, threshold=0.85):
    """Quita documentos muy similares entre sí."""
    diverse = [results[0]]

    for candidate in results[1:]:
        # Comparar con documentos ya seleccionados
        is_diverse = all(
            cosine_sim(candidate.embedding, selected.embedding) < threshold
            for selected in diverse
        )
        if is_diverse:
            diverse.append(candidate)

    return diverse
```

### Temporal Boosting

Da más peso a documentos recientes:

```python
def boost_by_recency(results, decay_factor=0.1):
    """Aumenta score de documentos recientes."""
    for result in results:
        age_days = (datetime.now() - result.date).days
        recency_boost = math.exp(-decay_factor * age_days / 365)
        result.score *= (1 + recency_boost)

    return sorted(results, key=lambda x: x.score, reverse=True)
```

---

## 🚀 Estrategias Avanzadas

### 1. **Parent-Child Retrieval**

Busca en chunks pequeños, retorna el documento completo:

```python
# Indexar con chunks pequeños (precisos)
small_chunks = chunk_document(doc, size=200)

# Buscar
retrieved_chunks = vector_db.search(query, top_k=5)

# Retornar documento padre completo
full_documents = [chunk.parent_document for chunk in retrieved_chunks]
```

### 2. **Contextual Retrieval** (Anthropic)

Añade contexto del documento a cada chunk antes de hacer embedding:

```python
for chunk in chunks:
    # Generar contexto con LLM
    context = llm.complete(f"""
    Document: {document.title}
    Chunk: {chunk.text}

    Provide brief context for this chunk (1 sentence):
    """)

    # Combinar para embedding
    chunk_with_context = f"{context}\n\n{chunk.text}"
    chunk.embedding = embed(chunk_with_context)
```

**Resultado**: Mejora recall en ~5-10%

### 3. **Fusion Retrieval**

Combina múltiples estrategias de retrieval:

```python
strategies = [
    lambda q: dense_retrieval(q),
    lambda q: sparse_retrieval(q),
    lambda q: hyde_retrieval(q),
    lambda q: multi_query_retrieval(q)
]

all_results = []
for strategy in strategies:
    results = strategy(query)
    all_results.append(results)

# Fusión con Reciprocal Rank Fusion
final = reciprocal_rank_fusion(all_results)
```

---

## 📊 Evaluación de Retrieval

### Métricas Clave

#### 1. **Recall@K**

¿Cuántos documentos relevantes encontramos en los top-K?

```python
def recall_at_k(retrieved, relevant, k=10):
    retrieved_k = set(retrieved[:k])
    return len(retrieved_k & relevant) / len(relevant)
```

#### 2. **Precision@K**

¿Qué proporción de los top-K son relevantes?

```python
def precision_at_k(retrieved, relevant, k=10):
    retrieved_k = set(retrieved[:k])
    return len(retrieved_k & relevant) / k
```

#### 3. **MRR** (Mean Reciprocal Rank)

Posición del primer resultado relevante:

```python
def mrr(retrieved, relevant):
    for i, doc in enumerate(retrieved, 1):
        if doc in relevant:
            return 1.0 / i
    return 0.0
```

#### 4. **NDCG** (Normalized Discounted Cumulative Gain)

Considera relevancia gradual y posición:

```python
from sklearn.metrics import ndcg_score

# relevance_scores: array de scores de relevancia
ndcg = ndcg_score([relevance_scores], [predicted_scores])
```

---

## 💡 Mejores Prácticas

### 1. ✅ Empieza Simple, Itera

```
1. Dense retrieval básico
2. Añade filtros por metadata
3. Experimenta con hybrid search
4. Añade re-ranking si es necesario
5. Query transformation para casos difíciles
```

### 2. ✅ Mide Todo

```python
# A/B test de estrategias
strategies = {
    'dense': dense_retrieval,
    'hybrid': hybrid_search,
    'hybrid_rerank': hybrid_with_rerank
}

for name, strategy in strategies.items():
    recall = evaluate_strategy(strategy, test_set)
    latency = measure_latency(strategy)
    print(f"{name}: Recall={recall}, Latency={latency}ms")
```

### 3. ✅ Optimiza el Embudo

```
Retrieval (1000 docs) → Filtros (100 docs) → Re-rank (10 docs) → LLM
  ⚡ Rápido               🎯 Preciso           💎 Muy preciso
```

---

## 🎓 Resumen del Módulo

Has aprendido:

✅ Dense retrieval para búsqueda semántica
✅ Sparse retrieval para keywords exactos
✅ Hybrid search combina lo mejor de ambos
✅ Re-ranking mejora precisión significativamente
✅ Query transformation para casos difíciles
✅ Filtrado y post-processing optimizan resultados

---

**[← Módulo 3: Chunking](../03-chunking/)** | **[Siguiente: Módulo 5 - Prompting →](../05-prompting/)**
