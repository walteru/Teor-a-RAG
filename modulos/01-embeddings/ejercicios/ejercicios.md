# Ejercicios Prácticos - Módulo 1: Embeddings

## 🎯 Objetivo

Estos ejercicios te ayudarán a comprender y aplicar los conceptos de embeddings en casos prácticos. Se organizan de básico a avanzado.

---

## 📚 Nivel 1: Fundamentos

### Ejercicio 1.1: Tu Primer Embedding

**Objetivo**: Generar y examinar embeddings básicos

```python
from sentence_transformers import SentenceTransformer

# TODO: Completa el código
model = SentenceTransformer('___')  # ¿Qué modelo usar?

textos = [
    "Hola mundo",
    "Buenos días",
    "El clima está soleado"
]

# Genera los embeddings
embeddings = model.encode(___)

# Responde:
# 1. ¿Cuántas dimensiones tiene cada embedding?
# 2. ¿Qué tipo de dato es (int, float, etc)?
# 3. ¿Todos los embeddings tienen la misma dimensión?
```

**Entregables**:
- Código funcional
- Respuestas a las preguntas
- Screenshot del output

---

### Ejercicio 1.2: Calculando Similitud

**Objetivo**: Implementar cálculo de similitud coseno desde cero

```python
import numpy as np

def cosine_similarity_manual(vec1, vec2):
    """
    Implementa similitud coseno sin usar librerías especializadas.

    Formula: cos(θ) = (A · B) / (||A|| * ||B||)
    """
    # TODO: Implementa la función
    pass

# Prueba tu función
vec_a = np.array([1, 2, 3])
vec_b = np.array([4, 5, 6])

resultado = cosine_similarity_manual(vec_a, vec_b)
print(f"Similitud: {resultado}")

# Verifica con la implementación de numpy
from numpy import dot
from numpy.linalg import norm
resultado_numpy = dot(vec_a, vec_b) / (norm(vec_a) * norm(vec_b))

# ¿Tu resultado coincide?
assert np.isclose(resultado, resultado_numpy), "¡Hay un error en tu implementación!"
```

**Entregables**:
- Función `cosine_similarity_manual` correcta
- Pruebas con al menos 3 pares de vectores diferentes

---

### Ejercicio 1.3: Comparación de Textos

**Objetivo**: Entender cómo la similitud refleja el significado

```python
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')

# Pares de textos
pares = [
    ("El gato duerme", "Un felino descansa"),
    ("El gato duerme", "El auto es rápido"),
    ("Me gusta la pizza", "Disfruto comer pizza"),
    ("Hace frío", "La temperatura es baja"),
    ("Hace frío", "Tengo hambre")
]

# TODO: Para cada par:
# 1. Genera embeddings
# 2. Calcula similitud
# 3. Interpreta el resultado

for texto1, texto2 in pares:
    # Tu código aquí
    pass
```

**Preguntas**:
1. ¿Qué par tiene mayor similitud?
2. ¿Qué par tiene menor similitud?
3. ¿Los resultados coinciden con tu intuición?
4. ¿Hay alguna similitud sorprendente?

---

## 📈 Nivel 2: Aplicaciones Prácticas

### Ejercicio 2.1: Sistema de FAQ

**Objetivo**: Crear un sistema que responda preguntas frecuentes

```python
from sentence_transformers import SentenceTransformer, util

# Base de FAQs
faqs = {
    "¿Cuál es el horario de atención?": "Atendemos de lunes a viernes de 9am a 6pm.",
    "¿Hacen envíos internacionales?": "Sí, enviamos a todos los países de Latinoamérica.",
    "¿Cuál es la política de devolución?": "Aceptamos devoluciones dentro de 30 días.",
    "¿Cómo puedo rastrear mi pedido?": "Usa el código de tracking que te enviamos por email.",
    "¿Aceptan tarjetas de crédito?": "Sí, aceptamos Visa, MasterCard y American Express."
}

# TODO: Implementa un sistema que:
# 1. Indexe las preguntas de las FAQs
# 2. Dado una pregunta de usuario, encuentre la FAQ más similar
# 3. Retorne la respuesta correspondiente

def buscar_faq(pregunta_usuario):
    # Tu código aquí
    pass

# Prueba con estas preguntas:
preguntas_test = [
    "¿A qué hora abren?",
    "¿Envían a Argentina?",
    "¿Puedo devolver un producto?",
    "¿Qué tarjetas aceptan?"
]

# Evalúa: ¿El sistema encuentra la FAQ correcta?
```

**Entregables**:
- Sistema funcional de FAQ
- Prueba con al menos 5 preguntas nuevas
- Análisis: ¿Cuándo funciona bien? ¿Cuándo falla?

---

### Ejercicio 2.2: Detección de Duplicados

**Objetivo**: Encontrar documentos duplicados o muy similares

```python
from sentence_transformers import SentenceTransformer, util

# Conjunto de documentos con algunos duplicados
documentos = [
    "La inteligencia artificial está transformando la industria.",
    "El aprendizaje automático es una rama de la IA.",
    "AI is transforming the industry.",  # Duplicado en inglés
    "Python es un lenguaje de programación.",
    "La IA está revolucionando las empresas.",  # Similar al primero
    "Python is a programming language.",  # Duplicado del 4
    "Los modelos de lenguaje son muy potentes.",
]

# TODO: Implementa una función que:
# 1. Compare todos los documentos entre sí
# 2. Encuentre pares con similitud > 0.7
# 3. Marque los posibles duplicados

def encontrar_duplicados(docs, umbral=0.7):
    """
    Encuentra documentos duplicados o muy similares.

    Args:
        docs: Lista de documentos
        umbral: Similitud mínima para considerar duplicado

    Returns:
        Lista de tuplas (idx1, idx2, similitud)
    """
    # Tu código aquí
    pass

duplicados = encontrar_duplicados(documentos)

# Muestra los resultados
for idx1, idx2, sim in duplicados:
    print(f"\nSimilitud: {sim:.3f}")
    print(f"Doc {idx1}: {documentos[idx1]}")
    print(f"Doc {idx2}: {documentos[idx2]}")
```

**Preguntas**:
1. ¿El sistema detecta duplicados en diferentes idiomas?
2. ¿Qué umbral es apropiado para tu caso de uso?
3. ¿Cómo manejarías documentos que son parecidos pero no duplicados?

---

### Ejercicio 2.3: Categorización Automática

**Objetivo**: Clasificar documentos en categorías usando embeddings

```python
from sentence_transformers import SentenceTransformer, util

# Categorías con ejemplos
categorias = {
    "Tecnología": [
        "Python es un lenguaje de programación",
        "Los algoritmos de IA son complejos",
        "El cloud computing está en auge"
    ],
    "Salud": [
        "El ejercicio es importante para la salud",
        "Una dieta balanceada previene enfermedades",
        "Dormir bien mejora el bienestar"
    ],
    "Finanzas": [
        "La bolsa de valores está volátil",
        "Invertir en fondos indexados es seguro",
        "La inflación afecta el poder adquisitivo"
    ]
}

# Nuevos documentos para clasificar
documentos_nuevos = [
    "Las criptomonedas son activos financieros digitales",
    "JavaScript es esencial para desarrollo web",
    "La meditación reduce el estrés",
    "Los bonos gubernamentales son inversiones conservadoras",
]

# TODO: Implementa un clasificador que:
# 1. Calcule el embedding promedio de cada categoría
# 2. Para cada documento nuevo, encuentre la categoría más similar
# 3. Asigne la categoría correspondiente

def clasificar_documento(doc, categorias):
    """
    Clasifica un documento en la categoría más similar.

    Returns:
        Tupla (categoria, confianza)
    """
    # Tu código aquí
    pass

# Clasifica los documentos nuevos
for doc in documentos_nuevos:
    categoria, confianza = clasificar_documento(doc, categorias)
    print(f"Doc: {doc[:50]}...")
    print(f"Categoría: {categoria} (confianza: {confianza:.3f})\n")
```

**Bonus**:
- Añade más categorías
- ¿Qué pasa si un documento no encaja en ninguna categoría?
- Implementa detección de documentos ambiguos (similitud similar a múltiples categorías)

---

## 🚀 Nivel 3: Avanzado

### Ejercicio 3.1: Benchmark de Modelos

**Objetivo**: Comparar diferentes modelos de embeddings

```python
from sentence_transformers import SentenceTransformer, util
import time

modelos = [
    'all-MiniLM-L6-v2',
    'all-mpnet-base-v2',
    'paraphrase-multilingual-MiniLM-L12-v2'
]

# Dataset de prueba
queries = [
    "¿Qué es machine learning?",
    "¿Cómo implementar RAG?",
    "Mejores prácticas de Python"
]

documentos = [
    "Machine learning es una rama de la IA que permite a las computadoras aprender.",
    "RAG combina retrieval con generation para mejorar respuestas de LLMs.",
    "En Python, sigue PEP 8 para código limpio y legible.",
    "La pizza napolitana tiene una masa delgada y crujiente.",
    "El fútbol es el deporte más popular del mundo."
]

# TODO: Para cada modelo:
# 1. Mide tiempo de carga del modelo
# 2. Mide tiempo de generación de embeddings
# 3. Calcula precisión en encontrar el doc correcto
# 4. Compara dimensionalidad
# 5. Crea una tabla comparativa

def benchmark_modelo(modelo_name, queries, docs):
    """
    Evalúa el rendimiento de un modelo.

    Returns:
        Dict con métricas: tiempo_carga, tiempo_embed, precision, dimensiones
    """
    # Tu código aquí
    pass

# Ejecuta el benchmark y crea una tabla comparativa
```

**Métricas a comparar**:
- Tiempo de carga del modelo
- Tiempo de embedding (docs y queries)
- Dimensionalidad
- Precisión (% de veces que encuentra el doc correcto)
- Memoria utilizada (bonus)

---

### Ejercicio 3.2: Caché Inteligente

**Objetivo**: Implementar caché para optimizar búsquedas repetidas

```python
from sentence_transformers import SentenceTransformer
import pickle
import os
import time

class BuscadorConCache:
    """
    Buscador semántico con caché de embeddings.
    """

    def __init__(self, modelo_name, cache_dir='cache/'):
        self.modelo = SentenceTransformer(modelo_name)
        self.cache_dir = cache_dir
        os.makedirs(cache_dir, exist_ok=True)

    def _cache_key(self, texto):
        """Genera una key única para el texto."""
        # TODO: Implementa (pista: usa hash)
        pass

    def get_embedding(self, texto, usar_cache=True):
        """
        Obtiene embedding con caché.

        Si existe en caché, lo carga.
        Si no, lo genera y lo guarda.
        """
        # TODO: Implementa la lógica de caché
        pass

    def limpiar_cache(self):
        """Elimina todos los embeddings cacheados."""
        # TODO: Implementa
        pass

# Prueba tu implementación
buscador = BuscadorConCache('all-MiniLM-L6-v2')

texto = "Los embeddings representan texto como vectores"

# Primera vez (sin caché)
start = time.time()
emb1 = buscador.get_embedding(texto, usar_cache=False)
tiempo_sin_cache = time.time() - start

# Segunda vez (con caché)
start = time.time()
emb2 = buscador.get_embedding(texto, usar_cache=True)
tiempo_con_cache = time.time() - start

print(f"Sin caché: {tiempo_sin_cache:.4f}s")
print(f"Con caché: {tiempo_con_cache:.4f}s")
print(f"Speedup: {tiempo_sin_cache / tiempo_con_cache:.1f}x")
```

**Bonus**:
- Implementa expiración de caché (TTL)
- Añade estadísticas (hit rate, miss rate)
- Implementa caché LRU (Least Recently Used)

---

### Ejercicio 3.3: Hybrid Search Básico

**Objetivo**: Combinar búsqueda semántica con keyword matching

```python
from sentence_transformers import SentenceTransformer, util
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np

class BuscadorHibrido:
    """
    Combina búsqueda semántica (embeddings) con búsqueda léxica (TF-IDF).
    """

    def __init__(self, alpha=0.5):
        """
        Args:
            alpha: Peso de la búsqueda semántica (1-alpha será TF-IDF)
                   0.0 = solo TF-IDF
                   1.0 = solo semántica
                   0.5 = 50/50
        """
        self.alpha = alpha
        self.modelo_semantic = SentenceTransformer('all-MiniLM-L6-v2')
        self.vectorizer_tfidf = TfidfVectorizer()

    def indexar(self, documentos):
        """Indexa documentos para ambas búsquedas."""
        # TODO:
        # 1. Genera embeddings semánticos
        # 2. Genera vectores TF-IDF
        pass

    def buscar(self, query, top_k=3):
        """
        Búsqueda híbrida combinando scores semánticos y léxicos.

        Returns:
            Lista de resultados ordenados por score combinado
        """
        # TODO:
        # 1. Score semántico (cosine similarity)
        # 2. Score TF-IDF
        # 3. Combinar: score_final = alpha * sem + (1-alpha) * tfidf
        # 4. Retornar top-K
        pass

# Evalúa con diferentes valores de alpha
documentos = [
    "Python es un lenguaje de programación interpretado",
    "JavaScript se usa para desarrollo web frontend",
    "SQL es un lenguaje para bases de datos relacionales",
    "Git es un sistema de control de versiones"
]

query = "lenguaje de programación"

for alpha in [0.0, 0.5, 1.0]:
    print(f"\n{'='*60}")
    print(f"Alpha = {alpha} ({'Solo TF-IDF' if alpha == 0 else 'Solo Semántico' if alpha == 1 else 'Híbrido'})")
    print('='*60)

    buscador = BuscadorHibrido(alpha=alpha)
    buscador.indexar(documentos)
    resultados = buscador.buscar(query, top_k=3)

    # Muestra resultados
    for i, res in enumerate(resultados, 1):
        print(f"{i}. {res}")
```

**Análisis**:
1. ¿Cuándo funciona mejor búsqueda semántica?
2. ¿Cuándo funciona mejor TF-IDF?
3. ¿Qué valor de alpha es óptimo?
4. ¿En qué casos el híbrido supera a ambos?

---

## 🏆 Proyecto Final: Sistema RAG Minimalista

**Objetivo**: Integrar todo lo aprendido en un sistema RAG simple

```python
"""
Sistema RAG Minimalista v1.0

Componentes:
1. Indexación de documentos con embeddings
2. Búsqueda semántica
3. Generación de respuesta con contexto

Nota: Usa un LLM mock para simular generación
(en módulos futuros usaremos LLMs reales)
"""

class MiniRAG:
    def __init__(self, modelo_embed='all-MiniLM-L6-v2'):
        """Inicializa el sistema RAG."""
        pass

    def agregar_documentos(self, documentos):
        """Agrega documentos a la base de conocimiento."""
        pass

    def recuperar_contexto(self, query, top_k=3):
        """Recupera los documentos más relevantes."""
        pass

    def generar_respuesta(self, query):
        """
        Pipeline completo de RAG:
        1. Recupera contexto relevante
        2. Construye prompt con contexto
        3. Genera respuesta (mock)
        """
        # TODO: Implementa el pipeline completo
        pass

# Prueba tu sistema
rag = MiniRAG()

# Base de conocimiento sobre Python
docs = [
    "Python fue creado por Guido van Rossum en 1991.",
    "Las listas en Python se declaran con corchetes: [1, 2, 3].",
    "Los diccionarios usan llaves: {'key': 'value'}.",
    "Python usa indentación para definir bloques de código.",
    "pip es el gestor de paquetes de Python."
]

rag.agregar_documentos(docs)

# Queries de prueba
queries = [
    "¿Quién creó Python?",
    "¿Cómo se declaran listas?",
    "¿Qué es pip?"
]

for q in queries:
    respuesta = rag.generar_respuesta(q)
    print(f"\nQ: {q}")
    print(f"A: {respuesta}")
```

**Requisitos**:
1. Indexación eficiente
2. Retrieval con top-K configurable
3. Prompt template que incluya el contexto
4. Respuesta mock que use el contexto recuperado
5. Métricas: tiempo de respuesta, docs recuperados

**Bonus**:
- Añadir metadata a documentos (fuente, fecha, etc.)
- Implementar filtros por metadata
- Streaming de respuestas
- Logs de todas las queries

---

## 📊 Criterios de Evaluación

### Ejercicios Nivel 1
- ✅ Código ejecuta sin errores
- ✅ Respuestas a preguntas conceptuales correctas
- ✅ Comprensión básica de embeddings

### Ejercicios Nivel 2
- ✅ Implementaciones funcionales
- ✅ Análisis de resultados
- ✅ Casos de prueba variados

### Ejercicios Nivel 3
- ✅ Código optimizado
- ✅ Análisis comparativo detallado
- ✅ Documentación clara

### Proyecto Final
- ✅ Sistema completo funcional
- ✅ Código bien estructurado
- ✅ Documentación y ejemplos
- ✅ Análisis de limitaciones

---

## 💡 Consejos

1. **No te saltes los ejercicios básicos**: Son la base para los avanzados
2. **Experimenta**: Cambia parámetros y observa qué pasa
3. **Mide todo**: Tiempo, memoria, precisión
4. **Documenta**: Escribe tus observaciones
5. **Comparte**: Discute tus resultados con otros

---

## 📚 Recursos de Ayuda

- [Documentación Sentence Transformers](https://www.sbert.net/)
- [Ejemplos del módulo](../ejemplos/)
- [Foro de discusión](#) (añade link a tu comunidad)

---

**[← Volver al Módulo 1](../README.md)** | **[Ver soluciones →](./soluciones/)**
