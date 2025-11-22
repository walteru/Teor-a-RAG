# Módulo 5: Prompting y Contextualización

## 🎯 Objetivos del módulo

Al finalizar este módulo, comprenderás:

- ✅ Cómo construir prompts efectivos para RAG
- ✅ Técnicas de contextualización
- ✅ Manejo de contextos largos
- ✅ Instrucciones claras para el LLM
- ✅ Citation y trazabilidad
- ✅ Manejo de casos especiales

---

## 📖 Anatomía de un Prompt RAG

### Estructura Básica

```
┌─────────────────────────────────────┐
│ SYSTEM PROMPT                       │  ← Rol e instrucciones generales
├─────────────────────────────────────┤
│ CONTEXTO RECUPERADO                 │  ← Documentos del retrieval
├─────────────────────────────────────┤
│ INSTRUCCIONES ESPECÍFICAS           │  ← Cómo usar el contexto
├─────────────────────────────────────┤
│ PREGUNTA DEL USUARIO                │  ← Query original
├─────────────────────────────────────┤
│ FORMATO DE RESPUESTA                │  ← Estructura deseada
└─────────────────────────────────────┘
```

### Ejemplo Completo

```python
def construct_rag_prompt(query, retrieved_docs):
    system = """Eres un asistente útil que responde preguntas basándote
    ÚNICAMENTE en el contexto proporcionado. Si la información no está
    en el contexto, di "No tengo suficiente información para responder"."""

    context = "\n\n".join([
        f"Documento {i+1}:\n{doc['text']}"
        for i, doc in enumerate(retrieved_docs)
    ])

    instructions = """
    Instrucciones:
    1. Responde basándote SOLO en el contexto proporcionado
    2. Cita las fuentes usando [Documento N]
    3. Si no estás seguro, indícalo
    4. Sé conciso pero completo
    """

    prompt = f"""
    {system}

    Contexto:
    {context}

    {instructions}

    Pregunta: {query}

    Respuesta:
    """

    return prompt
```

---

## 🎯 Técnicas de Prompting para RAG

### 1. **Instrucciones Claras de Groundedness**

```python
system_prompt = """
Eres un asistente que SOLO responde basándose en el contexto proporcionado.

REGLAS ESTRICTAS:
- ✅ Usa ÚNICAMENTE información del contexto
- ❌ NO uses tu conocimiento previo
- ❌ NO inventes información
- ❌ NO hagas suposiciones

Si la respuesta no está en el contexto, responde:
"No encuentro esa información en los documentos proporcionados."
"""
```

### 2. **Citation Forcing** (Forzar Citas)

```python
instructions = """
Responde la pregunta y CITA las fuentes así:

Ejemplo:
"RAG combina retrieval con generation [Doc 1]. Esto mejora
la precisión de las respuestas [Doc 2]."

IMPORTANTE: Cada afirmación debe tener su cita.
"""
```

### 3. **Step-by-Step Reasoning**

```python
instructions = """
Para responder:
1. Identifica qué documentos son relevantes para la pregunta
2. Extrae la información clave de cada documento
3. Sintetiza una respuesta coherente
4. Verifica que no hayas añadido información externa

Piensa paso a paso antes de responder.
"""
```

### 4. **Formato Estructurado**

```python
format_instructions = """
Formato de respuesta:

**Resumen**: [Respuesta breve en 1-2 oraciones]

**Detalles**:
- Punto 1 [Fuente]
- Punto 2 [Fuente]
- Punto 3 [Fuente]

**Fuentes**: Lista de documentos usados
"""
```

---

## 📚 Construcción del Contexto

### 1. **Ordenamiento de Documentos**

```python
def order_documents(docs, strategy='relevance'):
    if strategy == 'relevance':
        # Más relevante primero (por si hay truncamiento)
        return sorted(docs, key=lambda x: x['score'], reverse=True)

    elif strategy == 'reverse_relevance':
        # Menos relevante primero (recency bias - LLM favorece lo último)
        return sorted(docs, key=lambda x: x['score'])

    elif strategy == 'diversity':
        # Alternar entre diferentes fuentes/temas
        return diversify_order(docs)
```

**Recomendación**: **Reverse relevance** suele funcionar mejor (el LLM presta más atención a lo último).

### 2. **Formateo del Contexto**

#### Opción A: Numerado Simple

```python
context = "\n\n".join([
    f"[Documento {i+1}]\n{doc['text']}"
    for i, doc in enumerate(docs)
])
```

#### Opción B: Con Metadata

```python
context = "\n\n".join([
    f"""
    [Documento {i+1}]
    Fuente: {doc['source']}
    Fecha: {doc['date']}
    Relevancia: {doc['score']:.2f}

    {doc['text']}
    """
    for i, doc in enumerate(docs)
])
```

#### Opción C: XML-like (Mejor para Claude)

```python
context = "\n\n".join([
    f"""
    <document index="{i+1}">
    <source>{doc['source']}</source>
    <content>
    {doc['text']}
    </content>
    </document>
    """
    for i, doc in enumerate(docs)
])
```

### 3. **Limitación de Tokens**

```python
import tiktoken

def fit_context_to_limit(docs, max_tokens=4000, model="gpt-4"):
    encoder = tiktoken.encoding_for_model(model)
    context = ""
    used_tokens = 0

    for doc in docs:
        doc_text = f"\n\n[Doc {doc['id']}]\n{doc['text']}"
        doc_tokens = len(encoder.encode(doc_text))

        if used_tokens + doc_tokens <= max_tokens:
            context += doc_text
            used_tokens += doc_tokens
        else:
            # Truncar último documento si es posible
            remaining = max_tokens - used_tokens
            if remaining > 100:  # Mínimo útil
                truncated = truncate_to_tokens(doc_text, remaining, encoder)
                context += truncated
            break

    return context
```

---

## 🔍 Manejo de Contextos Largos

### Estrategia 1: Summarization

```python
def handle_long_context(docs, max_tokens=4000):
    if total_tokens(docs) <= max_tokens:
        return format_context(docs)

    # Si no cabe, resumir documentos menos relevantes
    top_docs = docs[:3]  # Mantener top 3 completos
    other_docs = docs[3:]

    # Resumir el resto
    summaries = [summarize_doc(doc) for doc in other_docs]

    context = format_context(top_docs) + "\n\nOtros documentos relevantes:\n"
    context += "\n".join([f"- {s}" for s in summaries])

    return context
```

### Estrategia 2: Hierarchical Retrieval

```python
# Primera pasada: retrieval amplio
initial_docs = retrieve(query, top_k=20)

# Segunda pasada: LLM selecciona los más relevantes
selection_prompt = f"""
De estos documentos, selecciona los 5 más relevantes para:
"{query}"

Documentos:
{format_docs_for_selection(initial_docs)}

Retorna solo los números de los documentos más relevantes.
"""

selected_indices = llm.complete(selection_prompt)
final_docs = [initial_docs[i] for i in selected_indices]
```

### Estrategia 3: Chunking del Contexto

```python
# Para queries muy complejas que requieren mucho contexto
def multi_hop_rag(query, docs):
    # Primera ronda: entender la query
    understanding = llm.complete(f"""
    Analiza esta pregunta y descomponla en sub-preguntas:
    {query}
    """)

    # Segunda ronda: responder cada sub-pregunta
    sub_answers = []
    for sub_q in understanding.split('\n'):
        relevant = filter_docs(docs, sub_q)
        answer = rag_answer(sub_q, relevant)
        sub_answers.append(answer)

    # Tercera ronda: sintetizar respuesta final
    final = llm.complete(f"""
    Basándote en estas respuestas parciales, responde:
    {query}

    Respuestas parciales:
    {sub_answers}
    """)

    return final
```

---

## 💬 Estilos de Prompting

### 1. **Strict RAG** (Solo contexto)

```python
prompt = f"""
Contexto:
{context}

Pregunta: {query}

Reglas:
- Solo usa la información del contexto
- Si no está en el contexto, di "No lo sé"

Respuesta:
"""
```

**Cuándo usar**: Legal, médico, compliance (zero tolerance para alucinaciones)

### 2. **Soft RAG** (Contexto + conocimiento)

```python
prompt = f"""
Contexto prioritario:
{context}

Pregunta: {query}

Responde principalmente usando el contexto, pero puedes
añadir conocimiento general si es útil. MARCA CLARAMENTE
qué viene del contexto y qué es conocimiento general.

Respuesta:
"""
```

**Cuándo usar**: Educativo, explicaciones, cuando el contexto puede ser incompleto

### 3. **Conversational RAG**

```python
prompt = f"""
Historial de conversación:
{chat_history}

Nuevo contexto recuperado:
{context}

Nueva pregunta: {query}

Responde considerando tanto el historial como el nuevo contexto.
Mantén la coherencia con mensajes anteriores.

Respuesta:
"""
```

**Cuándo usar**: Chatbots, asistentes conversacionales

---

## 🎯 Casos Especiales

### 1. **Cuando No Hay Resultados Relevantes**

```python
if max(doc_scores) < threshold:
    fallback_prompt = f"""
    No encontré documentos muy relevantes para: "{query}"

    Los documentos más cercanos tratan sobre:
    {summarize_topics(docs)}

    ¿Puedes:
    1. Reformular tu pregunta
    2. Ser más específico
    3. Preguntar sobre uno de los temas que encontré
    """
    return fallback_prompt
```

### 2. **Queries Ambiguas**

```python
clarification_prompt = f"""
Contexto:
{context}

Query ambigua: {query}

Esta pregunta podría referirse a:
{list_possible_interpretations(query, context)}

¿Puedes aclarar a cuál te refieres?
"""
```

### 3. **Multi-hop Queries** (Requieren múltiples pasos)

```python
multi_hop_prompt = f"""
Para responder "{query}", necesito conectar información
de múltiples documentos:

Paso 1: {substep_1}
Documento relevante: {doc_1}

Paso 2: {substep_2}
Documento relevante: {doc_2}

Respuesta final: [Sintetiza ambos pasos]
"""
```

---

## 📊 Templates Reutilizables

### Template 1: Q&A Básico

```python
QA_TEMPLATE = """
Usa el contexto para responder la pregunta.

Contexto:
{context}

Pregunta: {question}

Respuesta (cita fuentes):
"""
```

### Template 2: Summarization

```python
SUMMARY_TEMPLATE = """
Resume los siguientes documentos enfocándote en: {focus}

Documentos:
{context}

Resumen (máximo 3 párrafos):
"""
```

### Template 3: Comparison

```python
COMPARISON_TEMPLATE = """
Compara estos documentos según: {criteria}

Documentos:
{context}

Tabla comparativa:
| Criterio | Doc 1 | Doc 2 | Doc 3 |
|----------|-------|-------|-------|
...
"""
```

---

## 💡 Mejores Prácticas

### 1. ✅ Siempre Pide Citas

```python
# ❌ Mal
prompt = "Responde la pregunta"

# ✅ Bien
prompt = "Responde y cita las fuentes [Doc N]"
```

### 2. ✅ Testea con Edge Cases

```python
test_cases = [
    "Pregunta sin respuesta en contexto",
    "Pregunta ambigua",
    "Pregunta que requiere múltiples docs",
    "Contexto contradictorio"
]
```

### 3. ✅ Versiona tus Prompts

```python
PROMPTS = {
    'v1': basic_prompt,
    'v2': with_citations,
    'v3': step_by_step,
    'v4': structured_output
}

# A/B test
for version, prompt in PROMPTS.items():
    score = evaluate(prompt, test_set)
    print(f"{version}: {score}")
```

---

## 🎓 Resumen del Módulo

Has aprendido:

✅ Estructura de prompts RAG efectivos
✅ Cómo forzar groundedness y citations
✅ Formateo óptimo del contexto
✅ Manejo de contextos largos
✅ Diferentes estilos según el caso de uso
✅ Templates reutilizables

---

**[← Módulo 4: Retrieval](../04-retrieval/)** | **[Siguiente: Módulo 6 - Evaluación →](../06-evaluacion/)**
