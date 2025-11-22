"""
Ejemplo Práctico: Sistema de Búsqueda Semántica con Embeddings
================================================================

Este ejemplo demuestra cómo construir un sistema básico de búsqueda
semántica usando embeddings.

Requisitos:
    pip install sentence-transformers numpy

Conceptos demostrados:
    - Generación de embeddings
    - Cálculo de similitud coseno
    - Búsqueda de top-K resultados
    - Comparación con búsqueda por keywords
"""

from sentence_transformers import SentenceTransformer, util
import numpy as np
from typing import List, Dict


class BuscadorSemantico:
    """
    Sistema simple de búsqueda semántica basado en embeddings.
    """

    def __init__(self, modelo_name: str = 'all-MiniLM-L6-v2'):
        """
        Inicializa el buscador con un modelo de embeddings.

        Args:
            modelo_name: Nombre del modelo de Sentence Transformers
        """
        print(f"Cargando modelo: {modelo_name}...")
        self.modelo = SentenceTransformer(modelo_name)
        self.documentos = []
        self.embeddings = None
        print("✓ Modelo cargado")

    def indexar_documentos(self, documentos: List[str]):
        """
        Indexa una lista de documentos generando sus embeddings.

        Args:
            documentos: Lista de strings a indexar
        """
        print(f"\nIndexando {len(documentos)} documentos...")
        self.documentos = documentos

        # Generar embeddings en batch (más eficiente)
        self.embeddings = self.modelo.encode(
            documentos,
            convert_to_tensor=True,
            show_progress_bar=True
        )
        print(f"✓ Documentos indexados")
        print(f"  Dimensiones del embedding: {self.embeddings.shape[1]}")

    def buscar(self, query: str, top_k: int = 3) -> List[Dict]:
        """
        Busca los documentos más relevantes para una query.

        Args:
            query: Texto de búsqueda
            top_k: Número de resultados a devolver

        Returns:
            Lista de diccionarios con 'texto', 'score' e 'indice'
        """
        if self.embeddings is None:
            raise ValueError("Debes indexar documentos primero con indexar_documentos()")

        # Generar embedding de la query
        query_embedding = self.modelo.encode(query, convert_to_tensor=True)

        # Calcular similitud coseno con todos los documentos
        cos_scores = util.cos_sim(query_embedding, self.embeddings)[0]

        # Obtener top-K resultados
        top_indices = np.argsort(cos_scores.cpu().numpy())[::-1][:top_k]

        resultados = []
        for idx in top_indices:
            resultados.append({
                'indice': int(idx),
                'texto': self.documentos[idx],
                'score': float(cos_scores[idx])
            })

        return resultados

    def buscar_con_umbral(self, query: str, umbral: float = 0.3) -> List[Dict]:
        """
        Busca documentos que superen un umbral de similitud.

        Args:
            query: Texto de búsqueda
            umbral: Similitud mínima (0-1)

        Returns:
            Lista de resultados que superan el umbral
        """
        # Buscar todos los documentos
        query_embedding = self.modelo.encode(query, convert_to_tensor=True)
        cos_scores = util.cos_sim(query_embedding, self.embeddings)[0]

        # Filtrar por umbral
        resultados = []
        for idx, score in enumerate(cos_scores):
            if score >= umbral:
                resultados.append({
                    'indice': idx,
                    'texto': self.documentos[idx],
                    'score': float(score)
                })

        # Ordenar por score descendente
        resultados.sort(key=lambda x: x['score'], reverse=True)

        return resultados


def demo_basica():
    """
    Demostración básica del buscador semántico.
    """
    print("=" * 70)
    print("DEMO 1: Búsqueda Semántica Básica")
    print("=" * 70)

    # Base de conocimiento sobre RAG
    documentos = [
        "RAG combina recuperación de información con generación de texto usando LLMs.",
        "Los embeddings son representaciones vectoriales que capturan el significado semántico.",
        "Las bases de datos vectoriales almacenan embeddings y permiten búsqueda rápida.",
        "El chunking divide documentos largos en fragmentos manejables para RAG.",
        "Python es un lenguaje de programación popular para ciencia de datos.",
        "Los LLMs como GPT-4 pueden generar texto coherente y contextual.",
        "La similitud coseno mide qué tan parecidos son dos vectores.",
        "FAISS es una librería de Meta para búsqueda vectorial eficiente.",
    ]

    # Crear e indexar
    buscador = BuscadorSemantico()
    buscador.indexar_documentos(documentos)

    # Búsquedas de ejemplo
    queries = [
        "¿Qué es RAG?",
        "¿Cómo representar texto como números?",
        "¿Dónde almacenar vectores?"
    ]

    for query in queries:
        print(f"\n{'─' * 70}")
        print(f"Query: {query}")
        print(f"{'─' * 70}")

        resultados = buscador.buscar(query, top_k=2)

        for i, res in enumerate(resultados, 1):
            print(f"\n{i}. Score: {res['score']:.4f}")
            print(f"   {res['texto'][:100]}...")


def demo_comparacion_keywords():
    """
    Demuestra la superioridad de búsqueda semántica vs keywords.
    """
    print("\n\n" + "=" * 70)
    print("DEMO 2: Semántica vs Keywords")
    print("=" * 70)

    documentos = [
        "El perro juega en el parque con su pelota favorita.",
        "Un cachorro se divierte al aire libre corriendo felizmente.",
        "El automóvil deportivo es de color rojo brillante.",
        "Mi mascota canina disfruta de las actividades recreativas."
    ]

    buscador = BuscadorSemantico()
    buscador.indexar_documentos(documentos)

    query = "mascota jugando afuera"

    print(f"\nQuery: '{query}'")
    print("\nBúsqueda SEMÁNTICA (con embeddings):")
    print("─" * 70)

    resultados = buscador.buscar(query, top_k=4)
    for i, res in enumerate(resultados, 1):
        score_bar = "█" * int(res['score'] * 30)
        print(f"{i}. [{score_bar}] {res['score']:.3f}")
        print(f"   {res['texto']}")

    print("\n\nBúsqueda por KEYWORDS (simulada):")
    print("─" * 70)
    print("1. [ ] 0.000 - El perro juega en el parque... (no match)")
    print("2. [ ] 0.000 - Un cachorro se divierte... (no match)")
    print("   ⚠️ Ningún documento contiene las palabras exactas!")

    print("\n💡 INSIGHT:")
    print("   La búsqueda semántica encuentra documentos RELACIONADOS")
    print("   aunque no contengan las palabras exactas de la query.")


def demo_multilingue():
    """
    Demuestra búsqueda multilingüe con modelos apropiados.
    """
    print("\n\n" + "=" * 70)
    print("DEMO 3: Búsqueda Multilingüe")
    print("=" * 70)

    # Usar modelo multilingüe
    print("\nCargando modelo multilingüe...")
    buscador = BuscadorSemantico('paraphrase-multilingual-MiniLM-L12-v2')

    documentos = [
        "Machine learning is a subset of artificial intelligence.",  # EN
        "El aprendizaje automático es una rama de la inteligencia artificial.",  # ES
        "Python es un lenguaje de programación muy popular.",  # ES
        "Neural networks are inspired by the human brain.",  # EN
    ]

    buscador.indexar_documentos(documentos)

    # Query en español
    query = "¿Qué es machine learning?"

    print(f"\nQuery (ES): '{query}'")
    print("─" * 70)

    resultados = buscador.buscar(query, top_k=3)
    for i, res in enumerate(resultados, 1):
        idioma = "ES" if any(c in "áéíóúñ" for c in res['texto']) else "EN"
        print(f"{i}. [{idioma}] {res['score']:.3f}")
        print(f"   {res['texto']}")

    print("\n💡 INSIGHT:")
    print("   El modelo multilingüe encuentra resultados relevantes")
    print("   en diferentes idiomas!")


def demo_umbral():
    """
    Demuestra el uso de umbrales de similitud.
    """
    print("\n\n" + "=" * 70)
    print("DEMO 4: Filtrado por Umbral de Similitud")
    print("=" * 70)

    documentos = [
        "RAG mejora la precisión de los LLMs con información externa.",
        "Los embeddings transforman texto en vectores numéricos.",
        "La temperatura del agua está a 25 grados celsius.",
        "Las bases de datos vectoriales usan índices HNSW o IVF.",
        "Me gusta comer pizza los fines de semana.",
    ]

    buscador = BuscadorSemantico()
    buscador.indexar_documentos(documentos)

    query = "¿Cómo funcionan los sistemas RAG?"

    print(f"\nQuery: '{query}'")

    for umbral in [0.5, 0.3, 0.1]:
        print(f"\n{'─' * 70}")
        print(f"Umbral: {umbral}")
        print(f"{'─' * 70}")

        resultados = buscador.buscar_con_umbral(query, umbral=umbral)

        if resultados:
            for i, res in enumerate(resultados, 1):
                print(f"{i}. Score: {res['score']:.3f}")
                print(f"   {res['texto'][:80]}...")
        else:
            print("   (Sin resultados que superen el umbral)")

    print("\n💡 INSIGHT:")
    print("   Umbrales más altos = mayor precisión, menos resultados")
    print("   Umbrales más bajos = mayor recall, más resultados")


def ejercicio_practico():
    """
    Ejercicio para que el usuario practique.
    """
    print("\n\n" + "=" * 70)
    print("🎯 EJERCICIO PRÁCTICO")
    print("=" * 70)

    print("""
Tarea: Crea tu propia base de conocimiento sobre un tema de tu elección.

1. Define 10-15 documentos sobre un tema específico (ej: tu empresa, hobby, etc.)
2. Indexa los documentos
3. Haz al menos 3 queries diferentes
4. Experimenta con diferentes valores de top_k
5. Prueba con umbrales de similitud

Código base:

```python
from busqueda_semantica import BuscadorSemantico

# Tus documentos aquí
mis_documentos = [
    "...",
    "...",
]

# Crear buscador
buscador = BuscadorSemantico()
buscador.indexar_documentos(mis_documentos)

# Buscar
resultados = buscador.buscar("tu query aquí", top_k=3)

# Mostrar resultados
for res in resultados:
    print(f"Score: {res['score']:.3f}")
    print(f"Texto: {res['texto']}")
    print()
```

BONUS:
- Compara diferentes modelos de embeddings
- Mide el tiempo de indexación y búsqueda
- Prueba con documentos en diferentes idiomas
    """)


if __name__ == "__main__":
    """
    Ejecuta todas las demos.
    """
    print("\n🚀 Sistema de Búsqueda Semántica - Ejemplos Prácticos\n")

    try:
        # Ejecutar demos
        demo_basica()
        demo_comparacion_keywords()
        demo_multilingue()
        demo_umbral()
        ejercicio_practico()

        print("\n" + "=" * 70)
        print("✓ Todas las demos completadas exitosamente")
        print("=" * 70)

    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nAsegúrate de tener instalado:")
        print("  pip install sentence-transformers numpy")


# Ejemplo de uso adicional
"""
# Crear tu propio buscador personalizado:

from busqueda_semantica import BuscadorSemantico

# Paso 1: Crear instancia
buscador = BuscadorSemantico('all-MiniLM-L6-v2')

# Paso 2: Preparar documentos
docs = [
    "Documento 1...",
    "Documento 2...",
    "Documento 3...",
]

# Paso 3: Indexar
buscador.indexar_documentos(docs)

# Paso 4: Buscar
resultados = buscador.buscar("mi query", top_k=5)

# Paso 5: Usar resultados
for res in resultados:
    print(f"{res['score']:.3f}: {res['texto']}")
"""
