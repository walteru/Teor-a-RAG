# Módulo 6: Evaluación de Sistemas RAG

## 🎯 Objetivos del módulo

Al finalizar este módulo, comprenderás:

- ✅ Métricas para evaluar retrieval
- ✅ Métricas para evaluar generation
- ✅ Frameworks de evaluación (RAGAS, TruLens)
- ✅ Cómo crear datasets de evaluación
- ✅ A/B testing de sistemas RAG
- ✅ Monitoreo en producción

---

## 📊 Métricas de Retrieval

### 1. **Recall@K**

¿Encontramos los documentos relevantes?

```python
def recall_at_k(retrieved_docs, relevant_docs, k=10):
    """
    Recall@K = documentos relevantes recuperados / total documentos relevantes
    """
    retrieved_k = set([doc['id'] for doc in retrieved_docs[:k]])
    relevant = set([doc['id'] for doc in relevant_docs])

    return len(retrieved_k & relevant) / len(relevant)

# Ejemplo
retrieved = [{'id': 1}, {'id': 3}, {'id': 5}]
relevant = [{'id': 1}, {'id': 2}, {'id': 3}]

recall = recall_at_k(retrieved, relevant, k=3)
# → 0.67 (encontramos 2 de 3 relevantes)
```

### 2. **Precision@K**

¿Los documentos recuperados son relevantes?

```python
def precision_at_k(retrieved_docs, relevant_docs, k=10):
    """
    Precision@K = documentos relevantes recuperados / k
    """
    retrieved_k = set([doc['id'] for doc in retrieved_docs[:k]])
    relevant = set([doc['id'] for doc in relevant_docs])

    return len(retrieved_k & relevant) / k

# Ejemplo: 2 relevantes de 3 recuperados
precision = precision_at_k(retrieved, relevant, k=3)
# → 0.67
```

### 3. **MRR** (Mean Reciprocal Rank)

Posición del primer documento relevante:

```python
def mrr(retrieved_docs, relevant_docs):
    """
    MRR = 1 / posición del primer relevante
    """
    relevant_ids = set([doc['id'] for doc in relevant_docs])

    for i, doc in enumerate(retrieved_docs, 1):
        if doc['id'] in relevant_ids:
            return 1.0 / i

    return 0.0  # Ninguno relevante

# Ejemplo: primer relevante en posición 2
mrr_score = mrr(retrieved, relevant)
# → 0.5
```

### 4. **NDCG@K** (Normalized Discounted Cumulative Gain)

Considera relevancia gradual y posición:

```python
import numpy as np

def dcg_at_k(relevances, k):
    """DCG = Σ (2^rel - 1) / log2(position + 1)"""
    relevances = np.array(relevances[:k])
    if relevances.size == 0:
        return 0.0

    gains = 2**relevances - 1
    discounts = np.log2(np.arange(2, relevances.size + 2))
    return np.sum(gains / discounts)

def ndcg_at_k(retrieved, k=10):
    """NDCG normaliza DCG por el DCG ideal"""
    # Relevances reales
    actual_rel = [doc['relevance'] for doc in retrieved]

    # Relevances ideales (ordenadas)
    ideal_rel = sorted(actual_rel, reverse=True)

    dcg = dcg_at_k(actual_rel, k)
    idcg = dcg_at_k(ideal_rel, k)

    return dcg / idcg if idcg > 0 else 0.0
```

**Cuándo usar cada una**:

| Métrica | Qué mide | Cuándo usarla |
|---------|----------|---------------|
| **Recall@K** | ¿Encontramos todo? | Cuando importa no perder información |
| **Precision@K** | ¿Lo encontrado es relevante? | Cuando importa evitar falsos positivos |
| **MRR** | ¿Qué tan rápido encontramos algo bueno? | Cuando el usuario mira solo los primeros |
| **NDCG** | Calidad general del ranking | Evaluación completa del sistema |

---

## 📝 Métricas de Generation

### 1. **Faithfulness** (Fidelidad)

¿La respuesta está basada en el contexto proporcionado?

```python
def faithfulness_check(context, answer):
    """
    Usa un LLM para verificar si cada afirmación está en el contexto.
    """
    prompt = f"""
    Contexto:
    {context}

    Respuesta:
    {answer}

    ¿Todas las afirmaciones de la respuesta están respaldadas por el contexto?
    Responde solo: SÍ o NO

    Si NO, indica qué afirmaciones no están respaldadas.
    """

    result = llm.complete(prompt)
    return 'SÍ' in result.upper()
```

### 2. **Answer Relevance** (Relevancia)

¿La respuesta realmente responde la pregunta?

```python
def answer_relevance(query, answer):
    """
    Usa embeddings para medir similitud query-answer.
    """
    query_emb = embed(query)
    answer_emb = embed(answer)

    relevance = cosine_similarity(query_emb, answer_emb)
    return relevance
```

### 3. **Context Relevance** (Relevancia del Contexto)

¿El contexto recuperado es útil para la query?

```python
def context_relevance(query, context_docs):
    """
    Promedio de relevancia de cada documento al query.
    """
    query_emb = embed(query)
    scores = []

    for doc in context_docs:
        doc_emb = embed(doc['text'])
        score = cosine_similarity(query_emb, doc_emb)
        scores.append(score)

    return np.mean(scores)
```

### 4. **Groundedness Score**

¿Qué porcentaje de la respuesta está fundamentado en el contexto?

```python
def groundedness_score(context, answer):
    """
    Descompone la respuesta en claims y verifica cada uno.
    """
    # Extraer claims
    claims = extract_claims(answer)

    grounded_count = 0
    for claim in claims:
        if is_claim_in_context(claim, context):
            grounded_count += 1

    return grounded_count / len(claims) if claims else 0
```

---

## 🔬 Frameworks de Evaluación

### 1. **RAGAS** (RAG Assessment)

```python
from ragas import evaluate
from ragas.metrics import (
    faithfulness,
    answer_relevancy,
    context_recall,
    context_precision
)

# Dataset de evaluación
data = {
    'question': ["¿Qué es RAG?", ...],
    'answer': ["RAG es...", ...],
    'contexts': [[doc1, doc2], ...],
    'ground_truths': ["La respuesta correcta...", ...]
}

# Evaluar
result = evaluate(
    data,
    metrics=[
        faithfulness,
        answer_relevancy,
        context_recall,
        context_precision
    ]
)

print(result)
# {
#   'faithfulness': 0.92,
#   'answer_relevancy': 0.87,
#   'context_recall': 0.85,
#   'context_precision': 0.90
# }
```

**Métricas de RAGAS**:

- **Faithfulness**: ¿La respuesta está fundamentada en el contexto?
- **Answer Relevancy**: ¿La respuesta es relevante para la pregunta?
- **Context Recall**: ¿El contexto contiene la información necesaria?
- **Context Precision**: ¿El contexto es preciso (sin información irrelevante)?

### 2. **TruLens**

```python
from trulens_eval import TruChain, Feedback, Tru

# Wrapper de tu sistema RAG
tru_rag = TruChain(your_rag_chain)

# Definir feedbacks
f_qa_relevance = Feedback(openai.relevance).on_input_output()
f_qs_relevance = Feedback(openai.qs_relevance).on_input().on(
    Select.Record.app.combine_documents_chain._call.args.inputs.input_documents[:].page_content
)
f_groundedness = Feedback(openai.groundedness).on_output().on(
    Select.Record.app.combine_documents_chain._call.args.inputs.input_documents[:].page_content
)

# Ejecutar con monitoreo
with tru_rag as recording:
    response = your_rag_chain("¿Qué es RAG?")

# Ver resultados en dashboard
tru.run_dashboard()
```

---

## 🧪 Creando Datasets de Evaluación

### Enfoque 1: Manual (Gold Standard)

```python
eval_dataset = [
    {
        'query': '¿Qué es RAG?',
        'relevant_docs': ['doc_1', 'doc_5', 'doc_12'],
        'ground_truth_answer': 'RAG es un sistema que combina...',
        'metadata': {
            'category': 'definición',
            'difficulty': 'fácil'
        }
    },
    # ... más ejemplos
]
```

**Pros**: Máxima calidad
**Cons**: Costoso y lento

### Enfoque 2: Sintético (LLM-generated)

```python
def generate_eval_dataset(documents):
    """Genera queries sintéticas a partir de documentos."""
    dataset = []

    for doc in documents:
        # Generar pregunta
        question = llm.complete(f"""
        Basándote en este documento, genera una pregunta
        que pueda ser respondida con su contenido:

        {doc['text']}

        Pregunta:
        """)

        # Generar respuesta ground truth
        answer = llm.complete(f"""
        Responde esta pregunta basándote en el documento:

        Documento: {doc['text']}
        Pregunta: {question}

        Respuesta:
        """)

        dataset.append({
            'query': question,
            'relevant_docs': [doc['id']],
            'ground_truth_answer': answer,
            'source_doc': doc['id']
        })

    return dataset
```

**Pros**: Escalable, rápido
**Cons**: Menor calidad que manual

### Enfoque 3: Híbrido

```python
# 1. Generar sintéticamente
synthetic = generate_eval_dataset(docs)

# 2. Filtrar con LLM
high_quality = []
for item in synthetic:
    quality_score = assess_quality(item)
    if quality_score > 0.8:
        high_quality.append(item)

# 3. Revisión humana de muestra
sample = random.sample(high_quality, 50)
human_reviewed = manual_review(sample)

# 4. Dataset final
eval_dataset = high_quality + human_reviewed
```

---

## 📈 A/B Testing de Sistemas RAG

### Setup de Experimento

```python
class RAGExperiment:
    def __init__(self, variants, eval_dataset):
        self.variants = variants  # {'v1': rag_v1, 'v2': rag_v2}
        self.eval_dataset = eval_dataset

    def run_experiment(self):
        results = {}

        for name, rag_system in self.variants.items():
            print(f"Evaluando {name}...")

            metrics = {
                'recall': [],
                'precision': [],
                'faithfulness': [],
                'latency': []
            }

            for item in self.eval_dataset:
                # Medir latencia
                start = time.time()
                result = rag_system.query(item['query'])
                latency = time.time() - start

                # Métricas
                metrics['recall'].append(
                    recall_at_k(result['docs'], item['relevant_docs'])
                )
                metrics['precision'].append(
                    precision_at_k(result['docs'], item['relevant_docs'])
                )
                metrics['faithfulness'].append(
                    faithfulness_check(result['context'], result['answer'])
                )
                metrics['latency'].append(latency)

            # Promedios
            results[name] = {
                metric: np.mean(values)
                for metric, values in metrics.items()
            }

        return results

# Ejecutar
experiment = RAGExperiment(
    variants={
        'baseline': rag_baseline,
        'with_rerank': rag_with_reranking,
        'hybrid_search': rag_hybrid
    },
    eval_dataset=test_set
)

results = experiment.run_experiment()

# Resultados
print(pd.DataFrame(results).T)
```

### Análisis de Resultados

```python
import scipy.stats as stats

def statistical_significance(results_a, results_b, metric='recall'):
    """Test t de Student para significancia estadística."""
    values_a = [r[metric] for r in results_a]
    values_b = [r[metric] for r in results_b]

    t_stat, p_value = stats.ttest_ind(values_a, values_b)

    if p_value < 0.05:
        winner = 'A' if np.mean(values_a) > np.mean(values_b) else 'B'
        print(f"✅ Diferencia significativa (p={p_value:.4f})")
        print(f"   Ganador: Variante {winner}")
    else:
        print(f"❌ No hay diferencia significativa (p={p_value:.4f})")
```

---

## 🔍 Monitoreo en Producción

### Métricas a Trackear

```python
class RAGMonitor:
    def __init__(self):
        self.metrics = defaultdict(list)

    def log_query(self, query, results, user_feedback=None):
        """Registra cada query y sus resultados."""
        self.metrics['timestamp'].append(datetime.now())
        self.metrics['query'].append(query)
        self.metrics['num_results'].append(len(results['docs']))
        self.metrics['top_score'].append(results['docs'][0]['score'])
        self.metrics['latency'].append(results['latency'])

        if user_feedback:
            self.metrics['user_rating'].append(user_feedback['rating'])
            self.metrics['was_helpful'].append(user_feedback['helpful'])

    def daily_report(self):
        """Reporte diario de métricas."""
        df = pd.DataFrame(self.metrics)
        today = df[df['timestamp'].dt.date == datetime.now().date()]

        report = {
            'total_queries': len(today),
            'avg_latency': today['latency'].mean(),
            'avg_top_score': today['top_score'].mean(),
            'satisfaction_rate': today['was_helpful'].mean(),
            'low_score_queries': len(today[today['top_score'] < 0.7])
        }

        return report
```

### Alertas Automáticas

```python
def check_health(monitor):
    """Verifica la salud del sistema y genera alertas."""
    report = monitor.daily_report()

    alerts = []

    # Alerta: latencia alta
    if report['avg_latency'] > 2.0:  # >2 segundos
        alerts.append({
            'type': 'HIGH_LATENCY',
            'severity': 'WARNING',
            'value': report['avg_latency']
        })

    # Alerta: scores bajos
    if report['avg_top_score'] < 0.6:
        alerts.append({
            'type': 'LOW_RELEVANCE',
            'severity': 'CRITICAL',
            'value': report['avg_top_score']
        })

    # Alerta: baja satisfacción
    if report['satisfaction_rate'] < 0.7:
        alerts.append({
            'type': 'LOW_SATISFACTION',
            'severity': 'WARNING',
            'value': report['satisfaction_rate']
        })

    return alerts
```

---

## 💡 Mejores Prácticas

### 1. ✅ Evalúa Continuamente

```python
# Evalúa en cada iteración del desarrollo
versions = ['v1.0', 'v1.1', 'v1.2']
for v in versions:
    score = evaluate(rag_systems[v], test_set)
    print(f"{v}: {score}")
```

### 2. ✅ Usa Múltiples Métricas

```python
# No te bases en una sola métrica
metrics = {
    'retrieval': ['recall@10', 'ndcg@10'],
    'generation': ['faithfulness', 'relevance'],
    'ux': ['latency', 'user_rating']
}
```

### 3. ✅ Segmenta tu Evaluación

```python
# Evalúa por categoría de query
segments = {
    'simple': simple_queries,
    'complex': complex_queries,
    'multi_hop': multi_hop_queries
}

for segment, queries in segments.items():
    score = evaluate(rag, queries)
    print(f"{segment}: {score}")
```

---

## 🎓 Resumen del Módulo

Has aprendido:

✅ Métricas de retrieval: Recall, Precision, MRR, NDCG
✅ Métricas de generation: Faithfulness, Relevance, Groundedness
✅ Frameworks: RAGAS y TruLens
✅ Cómo crear datasets de evaluación
✅ A/B testing de sistemas RAG
✅ Monitoreo en producción

---

**[← Módulo 5: Prompting](../05-prompting/)** | **[Siguiente: Módulo 7 - Optimización →](../07-optimizacion/)**
