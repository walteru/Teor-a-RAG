# Módulo 7: Optimización de Sistemas RAG

## 🎯 Objetivos del módulo

Al finalizar este módulo, comprenderás:

- ✅ Cómo optimizar latencia y throughput
- ✅ Estrategias de caché
- ✅ Optimización de costos
- ✅ Escalabilidad horizontal
- ✅ Mejoras de calidad sin aumentar costos
- ✅ Monitoreo y debugging

---

## ⚡ Optimización de Latencia

### Pipeline RAG Típico

```
Query → Embedding → Vector Search → Re-rank → LLM → Response
(5ms)   (50ms)      (100ms)         (200ms)   (2000ms)  (2355ms total)
```

**Cuellos de botella comunes**:
1. 🐌 LLM generation (85% del tiempo)
2. Re-ranking (8%)
3. Vector search (4%)
4. Embedding generation (2%)
5. Otros (1%)

### 1. Optimizar LLM Generation

#### Usar Modelos Más Rápidos

```python
# Tier de modelos (velocidad vs calidad)
models = {
    'fast': 'gpt-3.5-turbo',      # ~500ms
    'balanced': 'gpt-4-turbo',    # ~1500ms
    'quality': 'gpt-4'            # ~3000ms
}

# Estrategia: Cascade
def cascade_llm(query, context, complexity_threshold=0.7):
    """Usa modelo rápido para queries simples."""
    complexity = assess_complexity(query)

    if complexity < complexity_threshold:
        return llm_fast.generate(query, context)
    else:
        return llm_quality.generate(query, context)
```

#### Streaming

```python
def stream_response(query, context):
    """Envía respuesta incrementalmente."""
    for chunk in llm.stream(query, context):
        yield chunk
        # Usuario ve resultados inmediatamente
```

#### Limitar Tokens de Output

```python
# ❌ Malo: sin límite
response = llm.generate(prompt)

# ✅ Bueno: límite explícito
response = llm.generate(prompt, max_tokens=300)
# Ahorra ~50% de tiempo en respuestas largas
```

### 2. Optimizar Vector Search

#### Usar Índices Apropiados

```python
# Para datasets pequeños (<100K)
index = faiss.IndexFlatL2(dimension)  # Exacto, rápido

# Para datasets medianos (100K-1M)
index = faiss.IndexHNSWFlat(dimension, 32)  # Balance

# Para datasets grandes (>1M)
index = faiss.IndexIVFFlat(quantizer, dimension, nlist=100)
```

#### Optimizar Parámetros de Búsqueda

```python
# HNSW: efSearch vs calidad
index = faiss.IndexHNSWFlat(d, M=32)

# ❌ Lento pero preciso
index.hnsw.efSearch = 128  # ~200ms, recall 98%

# ✅ Rápido, suficiente
index.hnsw.efSearch = 32   # ~50ms, recall 92%
```

### 3. Batch Processing

```python
# ❌ Procesar uno por uno
for query in queries:
    embedding = model.encode(query)
    results = index.search(embedding)

# ✅ Batch processing
embeddings = model.encode(queries, batch_size=32)
results = index.search(embeddings)
# ~3-5x más rápido
```

---

## 💾 Estrategias de Caché

### 1. **Caché de Embeddings**

```python
import hashlib
import redis

class EmbeddingCache:
    def __init__(self):
        self.redis = redis.Redis(host='localhost')

    def get_or_compute(self, text, model):
        # Hash del texto
        cache_key = hashlib.md5(text.encode()).hexdigest()

        # Intentar obtener del caché
        cached = self.redis.get(cache_key)
        if cached:
            return pickle.loads(cached)

        # Si no está, computar
        embedding = model.encode(text)

        # Guardar en caché (TTL 7 días)
        self.redis.setex(
            cache_key,
            604800,  # 7 días
            pickle.dumps(embedding)
        )

        return embedding
```

**Ahorro**: ~50ms por query en embeddings de documentos

### 2. **Caché de Resultados de Búsqueda**

```python
class SearchCache:
    def __init__(self, ttl=3600):
        self.cache = {}
        self.ttl = ttl

    def search_with_cache(self, query_text, top_k=10):
        cache_key = f"{query_text}:{top_k}"

        # Revisar caché
        if cache_key in self.cache:
            entry = self.cache[cache_key]
            if time.time() - entry['timestamp'] < self.ttl:
                return entry['results']

        # Buscar
        results = vector_db.search(query_text, top_k)

        # Cachear
        self.cache[cache_key] = {
            'results': results,
            'timestamp': time.time()
        }

        return results
```

**Ahorro**: ~150ms para queries repetidas

### 3. **Caché de Respuestas Completas**

```python
def cached_rag_query(query, ttl=1800):
    """Cache de respuestas completas (útil para FAQs)."""
    cache_key = normalize_query(query)

    # Revisar caché
    cached_response = cache.get(cache_key)
    if cached_response:
        return cached_response

    # Generar
    response = rag_system.query(query)

    # Cachear (30 min)
    cache.set(cache_key, response, ttl=ttl)

    return response
```

**Ahorro**: ~2000ms para queries idénticas o muy similares

### 4. **Semantic Caché**

```python
class SemanticCache:
    """Caché basado en similitud semántica."""

    def __init__(self, similarity_threshold=0.95):
        self.cache = []
        self.threshold = similarity_threshold

    def get(self, query):
        query_emb = embed(query)

        # Buscar query similar en caché
        for cached_query, cached_response, cached_emb in self.cache:
            similarity = cosine_sim(query_emb, cached_emb)
            if similarity > self.threshold:
                return cached_response

        return None

    def set(self, query, response):
        query_emb = embed(query)
        self.cache.append((query, response, query_emb))
```

**Ahorro**: Captura queries "casi" duplicadas

---

## 💰 Optimización de Costos

### 1. **Reducir Llamadas a APIs**

```python
# ❌ Costoso: embedding cada vez
for doc in documents:
    doc['embedding'] = openai_embed(doc['text'])  # $0.0001 por doc

# ✅ Económico: cachear embeddings
embeddings_cache = load_or_compute_embeddings(documents)
# Pagar solo una vez
```

### 2. **Usar Modelos Open Source Cuando Sea Posible**

```python
# Embeddings
# ❌ Costoso: OpenAI embeddings ($0.0001/1K tokens)
embeddings = openai.embeddings.create(...)

# ✅ Gratis: Sentence Transformers
model = SentenceTransformer('all-MiniLM-L6-v2')
embeddings = model.encode(texts)

# LLM para casos simples
# ❌ Costoso: GPT-4 para todo
# ✅ Económico: GPT-3.5 para queries simples, GPT-4 para complejas
```

### 3. **Reducir Tokens en Prompts**

```python
# ❌ Verbose
prompt = f"""
You are a helpful assistant. Please answer the following
question based on the context provided below. Make sure to
cite your sources and be as detailed as possible.

Context:
{very_long_context}

Question: {question}

Please provide a detailed answer:
"""

# ✅ Conciso
prompt = f"""
Contexto: {optimized_context}
Pregunta: {question}
Respuesta (cita fuentes):
"""
# Ahorra ~30% de tokens
```

### 4. **Smart Context Selection**

```python
def select_context_smartly(docs, max_tokens=2000):
    """Solo incluye la información más relevante."""

    # Opción 1: Truncar documentos largos
    docs = [truncate_to_tokens(doc, 500) for doc in docs]

    # Opción 2: Extractive summarization
    docs = [extract_key_sentences(doc, n=5) for doc in docs]

    # Opción 3: Re-ranking más agresivo
    docs = rerank_and_filter(docs, threshold=0.7)

    return docs
```

---

## 📈 Escalabilidad

### 1. **Sharding por Categoría**

```python
# Dividir índices por categoría/tema
indices = {
    'tech': VectorDB('tech_index'),
    'health': VectorDB('health_index'),
    'finance': VectorDB('finance_index')
}

def route_query(query):
    """Buscar solo en el índice relevante."""
    category = classify_query(query)
    return indices[category].search(query)
```

**Beneficio**: Búsqueda 3-5x más rápida al reducir espacio de búsqueda

### 2. **Procesamiento Asíncrono**

```python
import asyncio

async def rag_query_async(query):
    # Ejecutar en paralelo
    embedding_task = asyncio.create_task(embed_async(query))

    embedding = await embedding_task

    # Búsqueda y re-ranking en paralelo
    search_task = asyncio.create_task(search_async(embedding))
    rerank_task = asyncio.create_task(rerank_async(await search_task))

    docs = await rerank_task
    response = await llm_async(query, docs)

    return response
```

### 3. **Load Balancing**

```python
# Múltiples réplicas del vector DB
vector_dbs = [
    VectorDB('replica_1'),
    VectorDB('replica_2'),
    VectorDB('replica_3')
]

def search_load_balanced(query):
    """Round-robin entre réplicas."""
    replica = random.choice(vector_dbs)
    return replica.search(query)
```

---

## 🎯 Mejoras de Calidad Sin Costos

### 1. **Mejor Chunking**

```python
# ❌ Chunking básico
chunks = [text[i:i+500] for i in range(0, len(text), 500)]

# ✅ Chunking semántico
chunks = semantic_chunking(text, similarity_threshold=0.7)
# Mejora recall en ~10% sin costo adicional
```

### 2. **Query Preprocessing**

```python
def preprocess_query(query):
    """Normalizar y expandir query sin LLM."""

    # Corrección ortográfica
    query = spell_check(query)

    # Normalización
    query = normalize_text(query)

    # Expansión con sinónimos (sin LLM)
    query = expand_with_wordnet(query)

    return query
```

### 3. **Metadata Filtering**

```python
def smart_filter(query, docs):
    """Filtrar por metadata para mejorar precisión."""

    # Detectar fecha en query
    date_filter = extract_date_filter(query)
    if date_filter:
        docs = [d for d in docs if d['date'] >= date_filter]

    # Detectar lenguaje
    lang = detect_language(query)
    docs = [d for d in docs if d['language'] == lang]

    return docs
```

---

## 🔍 Monitoreo y Debugging

### Dashboard de Métricas

```python
class RAGMonitor:
    def __init__(self):
        self.metrics = defaultdict(list)

    def track_query(self, query, results, latency):
        self.metrics['latency'].append(latency)
        self.metrics['num_results'].append(len(results))
        self.metrics['top_score'].append(results[0]['score'])
        self.metrics['cache_hit'].append(results.get('from_cache', False))

    def get_stats(self):
        return {
            'avg_latency': np.mean(self.metrics['latency']),
            'p95_latency': np.percentile(self.metrics['latency'], 95),
            'p99_latency': np.percentile(self.metrics['latency'], 99),
            'cache_hit_rate': np.mean(self.metrics['cache_hit']),
            'avg_top_score': np.mean(self.metrics['top_score'])
        }
```

### Profiling

```python
import cProfile

def profile_rag_query(query):
    """Identificar cuellos de botella."""
    profiler = cProfile.Profile()
    profiler.enable()

    result = rag_system.query(query)

    profiler.disable()
    profiler.print_stats(sort='cumtime')

    return result
```

### Logging Detallado

```python
import logging

def query_with_logging(query):
    logger.info(f"Query: {query}")

    start = time.time()
    embedding = embed(query)
    logger.info(f"Embedding: {time.time()-start:.2f}s")

    start = time.time()
    docs = search(embedding)
    logger.info(f"Search: {time.time()-start:.2f}s, {len(docs)} docs")

    start = time.time()
    response = llm.generate(query, docs)
    logger.info(f"Generation: {time.time()-start:.2f}s")

    return response
```

---

## 📊 Benchmark de Optimizaciones

### Comparación de Estrategias

| Optimización | Latencia | Costo | Complejidad | Ganancia |
|--------------|----------|-------|-------------|----------|
| **Caché de embeddings** | -50ms | -20% | Baja | ⭐⭐⭐ |
| **Caché de búsqueda** | -150ms | -30% | Baja | ⭐⭐⭐⭐ |
| **Modelos más rápidos** | -1500ms | +50% | Media | ⭐⭐⭐ |
| **Batch processing** | -200ms | 0% | Baja | ⭐⭐ |
| **Sharding** | -300ms | 0% | Alta | ⭐⭐⭐⭐ |
| **Async processing** | -400ms | 0% | Media | ⭐⭐⭐⭐ |

---

## 💡 Mejores Prácticas

### 1. ✅ Mide Antes de Optimizar

```python
# Baseline
baseline = benchmark_system(rag_v1, test_queries)

# Optimización
optimized = benchmark_system(rag_v2, test_queries)

# Comparar
improvement = (baseline['latency'] - optimized['latency']) / baseline['latency']
print(f"Mejora: {improvement*100:.1f}%")
```

### 2. ✅ Optimiza el Cuello de Botella

```python
# Identificar el 80/20
components = {
    'embedding': 50ms,
    'search': 100ms,
    'rerank': 200ms,
    'llm': 2000ms  # ← 85% del tiempo, empieza aquí
}
```

### 3. ✅ Trade-offs Conscientes

```python
# Ejemplo: latencia vs precisión
configs = {
    'fast': {'recall': 0.85, 'latency': 500},
    'balanced': {'recall': 0.92, 'latency': 1200},
    'quality': {'recall': 0.97, 'latency': 2500}
}

# Elige según tu caso de uso
```

---

## 🎓 Resumen del Módulo

Has aprendido:

✅ LLM generation es el principal cuello de botella (85% del tiempo)
✅ Caché puede reducir latencia hasta 70% para queries repetidas
✅ Modelos open source reducen costos significativamente
✅ Sharding y async processing mejoran escalabilidad
✅ Medir antes de optimizar es crítico
✅ Hay trade-offs entre latencia, calidad y costos

---

**[← Módulo 6: Evaluación](../06-evaluacion/)** | **[Siguiente: Módulo 8 - Fine-tuning →](../08-fine-tuning/)**
