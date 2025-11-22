# Módulo 1: Embeddings y Representación Vectorial

## 🎯 Objetivos del módulo

Al finalizar este módulo, comprenderás:

- ✅ Qué son los embeddings y cómo funcionan
- ✅ Espacios vectoriales y similitud semántica
- ✅ Diferentes modelos de embeddings y cuándo usar cada uno
- ✅ Cómo generar y comparar embeddings
- ✅ Dimensionalidad y trade-offs
- ✅ Mejores prácticas para embeddings en RAG

---

## 📖 ¿Qué son los Embeddings?

Los **embeddings** son representaciones numéricas (vectores) de texto que capturan su significado semántico. Transforman palabras, frases o documentos en puntos en un espacio multidimensional donde **textos similares están cerca** unos de otros.

### De Texto a Números

```
Texto: "El gato está en el tejado"
        ↓
Modelo de embeddings
        ↓
Vector: [0.23, -0.45, 0.78, ..., 0.12]  (ej: 768 dimensiones)
```

### Visualización Conceptual

Aunque los embeddings reales tienen cientos de dimensiones (384, 768, 1536, etc.), podemos visualizar el concepto en 2D:

```
        gato •
              \
               • perro


    rey •     • reina


            • automóvil
              /
         coche •
```

**Observa**:
- "gato" y "perro" están cerca (ambos son mascotas)
- "rey" y "reina" están cerca (realeza)
- "automóvil" y "coche" están muy cerca (sinónimos)

---

## 🧮 Fundamentos Matemáticos

### Vectores y Espacios Vectoriales

Un embedding es un **vector en un espacio de alta dimensionalidad**:

```python
# Ejemplo simplificado en 5 dimensiones
embedding_1 = [0.2, -0.5, 0.8, 0.1, -0.3]
embedding_2 = [0.3, -0.4, 0.7, 0.2, -0.2]
```

En la práctica, los embeddings modernos tienen **384-1536 dimensiones**.

### Similitud Semántica

Para comparar embeddings, usamos métricas de distancia/similitud:

#### 1. **Cosine Similarity** (Similitud Coseno) 🌟 Más usado

Mide el ángulo entre dos vectores (independiente de la magnitud):

```
cosine_similarity(A, B) = (A · B) / (||A|| * ||B||)
```

**Rango**: -1 a 1
- 1 = Idénticos
- 0 = Ortogonales (no relacionados)
- -1 = Opuestos

```python
import numpy as np

def cosine_similarity(vec1, vec2):
    dot_product = np.dot(vec1, vec2)
    norm_a = np.linalg.norm(vec1)
    norm_b = np.linalg.norm(vec2)
    return dot_product / (norm_a * norm_b)

# Ejemplo
vec_perro = [0.2, 0.8, 0.1]
vec_gato = [0.3, 0.7, 0.2]
vec_auto = [0.9, 0.1, 0.0]

print(cosine_similarity(vec_perro, vec_gato))  # ~0.95 (muy similar)
print(cosine_similarity(vec_perro, vec_auto))  # ~0.35 (menos similar)
```

#### 2. **Euclidean Distance** (Distancia Euclidiana)

Distancia en línea recta entre dos puntos:

```
euclidean_distance(A, B) = sqrt(Σ(A_i - B_i)²)
```

**Rango**: 0 a ∞
- 0 = Idénticos
- Mayor valor = Más diferentes

#### 3. **Dot Product** (Producto Punto)

Multiplicación directa de vectores:

```
dot_product(A, B) = Σ(A_i * B_i)
```

**Ventaja**: Más rápido computacionalmente
**Desventaja**: Sensible a la magnitud de los vectores

### ¿Cuál usar en RAG?

| Métrica | Uso en RAG | Ventajas | Desventajas |
|---------|-----------|----------|-------------|
| **Cosine** | ⭐ Más común | Normalizado, intuitivo | Más lento |
| **Dot Product** | Común en producción | Más rápido | Requiere normalización |
| **Euclidean** | Menos común | Simple | Sensible a magnitud |

**Recomendación**: Cosine similarity para empezar, dot product si necesitas optimizar velocidad.

---

## 🤖 Modelos de Embeddings

### Categorías de Modelos

#### 1. **Modelos de Propósito General**

**Sentence Transformers** (Open Source)
- **all-MiniLM-L6-v2**: Rápido, 384 dims
- **all-mpnet-base-v2**: Balance calidad/velocidad, 768 dims
- **multilingual-e5-large**: Multiidioma, 1024 dims

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')
embedding = model.encode("RAG es muy útil para sistemas de Q&A")
print(len(embedding))  # 384
```

**OpenAI Embeddings** (Propietario)
- **text-embedding-3-small**: 1536 dims, económico
- **text-embedding-3-large**: 3072 dims, mejor calidad

```python
from openai import OpenAI

client = OpenAI()
response = client.embeddings.create(
    model="text-embedding-3-small",
    input="RAG es muy útil para sistemas de Q&A"
)
embedding = response.data[0].embedding
print(len(embedding))  # 1536
```

**Cohere Embeddings**
- **embed-multilingual-v3.0**: Multiidioma
- Dimensiones configurables (256-1024)

#### 2. **Modelos Especializados**

**Dominio Técnico**:
- **CodeBERT**: Especializado en código
- **BioBERT**: Dominio médico
- **FinBERT**: Dominio financiero

**Búsqueda**:
- **BGE** (BAAI General Embedding): Optimizado para retrieval
- **E5**: Embeddings de Microsoft para búsqueda

#### 3. **Modelos Multilingües**

- **LaBSE**: 109 idiomas
- **multilingual-e5**: 100+ idiomas
- **paraphrase-multilingual**: Enfoque en español

### Comparación de Modelos Populares

| Modelo | Dims | Velocidad | Calidad | Español | Costo |
|--------|------|-----------|---------|---------|-------|
| all-MiniLM-L6-v2 | 384 | ⚡⚡⚡ | ⭐⭐ | ❌ | Gratis |
| all-mpnet-base-v2 | 768 | ⚡⚡ | ⭐⭐⭐ | ❌ | Gratis |
| multilingual-e5-large | 1024 | ⚡ | ⭐⭐⭐⭐ | ✅ | Gratis |
| OpenAI small | 1536 | ⚡⚡⚡ | ⭐⭐⭐⭐ | ✅ | $$ |
| OpenAI large | 3072 | ⚡⚡ | ⭐⭐⭐⭐⭐ | ✅ | $$$ |
| Cohere v3 | 1024 | ⚡⚡ | ⭐⭐⭐⭐ | ✅ | $$ |

### ¿Qué modelo elegir?

**Para empezar (español)**:
```python
# Gratis y buena calidad
model = SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2')
```

**Para producción con presupuesto**:
```python
# Mejor balance calidad/costo
from openai import OpenAI
# usar text-embedding-3-small
```

**Para máxima calidad**:
```python
# Best in class
# OpenAI text-embedding-3-large o Cohere embed-multilingual-v3.0
```

---

## 🔧 Generando Embeddings: Ejemplos Prácticos

### Ejemplo 1: Embeddings Básicos

```python
from sentence_transformers import SentenceTransformer
import numpy as np

# Cargar modelo
model = SentenceTransformer('all-MiniLM-L6-v2')

# Textos de ejemplo
textos = [
    "El perro juega en el parque",
    "Un cachorro se divierte al aire libre",
    "El automóvil es de color rojo",
]

# Generar embeddings
embeddings = model.encode(textos)

print(f"Shape: {embeddings.shape}")  # (3, 384)
print(f"Tipo: {type(embeddings)}")   # numpy.ndarray
```

### Ejemplo 2: Calculando Similitud

```python
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')

# Textos
query = "¿Cómo implementar RAG?"
docs = [
    "RAG se implementa combinando retrieval y generation",
    "Para hacer pizza necesitas masa, salsa y queso",
    "El sistema RAG usa embeddings para buscar documentos"
]

# Embeddings
query_emb = model.encode(query)
docs_emb = model.encode(docs)

# Calcular similitud
similitudes = util.cos_sim(query_emb, docs_emb)[0]

# Mostrar resultados
for doc, score in zip(docs, similitudes):
    print(f"Similitud: {score:.3f} - {doc[:50]}...")

# Output esperado:
# Similitud: 0.652 - RAG se implementa combinando retrieval y gene...
# Similitud: 0.143 - Para hacer pizza necesitas masa, salsa y ques...
# Similitud: 0.598 - El sistema RAG usa embeddings para buscar docu...
```

### Ejemplo 3: Búsqueda Semántica Simple

```python
from sentence_transformers import SentenceTransformer, util
import numpy as np

# Modelo
model = SentenceTransformer('all-MiniLM-L6-v2')

# Base de conocimiento
knowledge_base = [
    "Python es un lenguaje de programación",
    "Los embeddings representan texto como vectores",
    "RAG mejora las respuestas de los LLMs",
    "JavaScript se usa para desarrollo web",
    "Los vectores tienen múltiples dimensiones"
]

# Indexar
kb_embeddings = model.encode(knowledge_base)

# Función de búsqueda
def buscar(query, top_k=2):
    query_emb = model.encode(query)
    scores = util.cos_sim(query_emb, kb_embeddings)[0]

    # Top K resultados
    top_indices = np.argsort(scores)[::-1][:top_k]

    resultados = []
    for idx in top_indices:
        resultados.append({
            'texto': knowledge_base[idx],
            'score': float(scores[idx])
        })
    return resultados

# Buscar
query = "¿Qué son los embeddings?"
resultados = buscar(query)

for i, res in enumerate(resultados, 1):
    print(f"{i}. [{res['score']:.3f}] {res['texto']}")

# Output:
# 1. [0.687] Los embeddings representan texto como vectores
# 2. [0.512] Los vectores tienen múltiples dimensiones
```

### Ejemplo 4: Batch Processing (Eficiencia)

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

# Procesar muchos documentos eficientemente
documentos = ["doc " + str(i) for i in range(1000)]

# ❌ Ineficiente - uno por uno
# embeddings = [model.encode(doc) for doc in documentos]

# ✅ Eficiente - batch processing
embeddings = model.encode(
    documentos,
    batch_size=32,  # Procesa 32 a la vez
    show_progress_bar=True
)

print(f"Procesados {len(embeddings)} documentos")
```

---

## 📏 Dimensionalidad: ¿Más es mejor?

### Trade-offs de Dimensionalidad

| Dimensiones | Ventajas | Desventajas | Uso |
|-------------|----------|-------------|-----|
| **384** | ⚡ Rápido, menos storage | Menor capacidad semántica | Prototipos, escala grande |
| **768** | Balance óptimo | - | Mayoría de casos |
| **1536** | Alta calidad semántica | Más lento, más storage | Máxima calidad |
| **3072** | Máxima capacidad | Muy costoso en compute/storage | Casos ultra-específicos |

### ¿Cómo elegir?

**Considera**:
1. **Volumen de datos**: Millones de docs → dimensiones menores
2. **Latencia**: Tiempo real → dimensiones menores
3. **Calidad requerida**: Legal/Médico → dimensiones mayores
4. **Presupuesto**: Storage caro → dimensiones menores

**Regla general**: **768 dimensiones es el sweet spot** para la mayoría de aplicaciones RAG.

---

## 🎯 Mejores Prácticas para RAG

### 1. ✅ Normaliza tus embeddings

```python
import numpy as np

def normalizar(embedding):
    norm = np.linalg.norm(embedding)
    return embedding / norm

# Usar dot product en lugar de cosine si normalizas
```

### 2. ✅ Usa el mismo modelo para query y documentos

```python
# ❌ MAL
docs_emb = model_A.encode(docs)
query_emb = model_B.encode(query)  # Diferentes espacios vectoriales!

# ✅ BIEN
model = SentenceTransformer('all-MiniLM-L6-v2')
docs_emb = model.encode(docs)
query_emb = model.encode(query)
```

### 3. ✅ Considera modelos especializados

Si tu dominio es muy específico (código, medicina, legal), usa modelos especializados:

```python
# Para código
model = SentenceTransformer('microsoft/codebert-base')

# Para español
model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')
```

### 4. ✅ Experimenta con diferentes modelos

```python
modelos = [
    'all-MiniLM-L6-v2',
    'all-mpnet-base-v2',
    'paraphrase-multilingual-MiniLM-L12-v2'
]

for modelo_name in modelos:
    model = SentenceTransformer(modelo_name)
    # Evalúa en tu dataset
    score = evaluar_modelo(model, test_queries, test_docs)
    print(f"{modelo_name}: {score}")
```

### 5. ✅ Caché de embeddings

Los embeddings de documentos no cambian, ¡cachéalos!

```python
import pickle

# Guardar
with open('embeddings_cache.pkl', 'wb') as f:
    pickle.dump(embeddings, f)

# Cargar
with open('embeddings_cache.pkl', 'rb') as f:
    embeddings = pickle.load(f)
```

---

## ⚠️ Limitaciones de los Embeddings

### 1. **Longitud Máxima**

Los modelos tienen límite de tokens:
- Sentence Transformers: ~256-512 tokens
- OpenAI: ~8191 tokens

**Solución**: Chunking (Módulo 3)

### 2. **Contexto Local vs Global**

Los embeddings capturan significado promedio:

```python
texto = "El banco está al lado del río. Deposité dinero en el banco."
# El embedding mezclará ambos significados de "banco"
```

**Solución**: Chunks más pequeños y contextuales

### 3. **No capturan estructura**

```python
"El perro muerde al hombre"
vs
"El hombre muerde al perro"
# Embeddings similares pero significados muy diferentes!
```

**Solución**: Combinar con métodos de búsqueda léxica (BM25)

### 4. **Dominio específico**

Modelos generales pueden fallar en jerga muy técnica:

```python
query = "¿Cómo funciona el HNSW index?"
# Modelo general puede no entender la especificidad
```

**Solución**: Fine-tuning o usar modelos especializados

---

## 🧪 Ejercicio Práctico: Tu Primer Sistema de Búsqueda

Ver: [ejemplos/busqueda_semantica.py](./ejemplos/busqueda_semantica.py)

---

## 📚 Recursos Adicionales

Ver: [recursos.md](./recursos.md) para papers, tutoriales y herramientas.

---

## 🎓 Resumen del Módulo

Has aprendido:

✅ Los embeddings son representaciones vectoriales de texto
✅ Similitud coseno es la métrica más usada
✅ Diferentes modelos tienen diferentes trade-offs
✅ 768 dimensiones es el sweet spot
✅ Normalización y caché mejoran eficiencia
✅ Los embeddings tienen limitaciones que se abordan con chunking y hybrid search

---

**[← Módulo 0: Introducción](../00-introduccion/)** | **[Siguiente: Módulo 2 - Bases de Datos Vectoriales →](../02-bases-vectoriales/)**
