# Glosario de Términos RAG

## A

**ANN** (Approximate Nearest Neighbors)
- Algoritmos para encontrar vecinos cercanos aproximados en espacios vectoriales
- Más rápido que búsqueda exacta, con pequeña pérdida de precisión
- Ejemplos: HNSW, IVF

**Augmentation**
- Proceso de enriquecer el prompt con contexto recuperado
- Segunda fase del pipeline RAG (después de Retrieval)

## B

**BM25** (Best Matching 25)
- Algoritmo de ranking para búsqueda basada en keywords
- Versión mejorada de TF-IDF
- Usado en sparse retrieval

**Batch Processing**
- Procesar múltiples elementos a la vez en lugar de uno por uno
- Mejora eficiencia en embedding y búsqueda

## C

**Chunk / Chunking**
- Fragmento de documento
- Proceso de dividir documentos largos en fragmentos manejables
- Crítico para RAG efectivo

**Cosine Similarity** (Similitud Coseno)
- Métrica para medir similitud entre vectores
- Rango: -1 (opuestos) a 1 (idénticos)
- Más usada en RAG

**Context Window**
- Cantidad máxima de tokens que un LLM puede procesar
- Ejemplos: GPT-4 (128K), Claude (200K)

**Cross-Encoder**
- Modelo que procesa query y documento juntos
- Más preciso que bi-encoder pero más lento
- Usado para re-ranking

## D

**Dense Retrieval**
- Búsqueda basada en embeddings (vectores densos)
- Captura similitud semántica
- Contraste con sparse retrieval

**Document Store**
- Base de datos que almacena documentos originales
- Separado del vector store en arquitecturas más complejas

**Dot Product** (Producto Punto)
- Operación matemática entre dos vectores
- Usado como métrica de similitud (más rápido que cosine)

## E

**Embedding**
- Representación vectorial numérica de texto
- Captura significado semántico
- Típicamente 384-1536 dimensiones

**Embedding Model**
- Modelo que convierte texto en embeddings
- Ejemplos: Sentence Transformers, OpenAI embeddings

**Euclidean Distance** (Distancia Euclidiana)
- Distancia en línea recta entre dos puntos
- Métrica de similitud alternativa a cosine

## F

**FAISS** (Facebook AI Similarity Search)
- Librería de Meta para búsqueda vectorial eficiente
- Soporta múltiples índices (HNSW, IVF, PQ)

**Faithfulness** (Fidelidad)
- Métrica que mide si la respuesta está fundamentada en el contexto
- Clave para evitar alucinaciones

**Fine-tuning**
- Entrenar un modelo en datos específicos
- Alternativa/complemento a RAG

## G

**Generation**
- Tercera fase de RAG: generar respuesta con LLM
- Usa contexto recuperado y augmentado

**Groundedness**
- Qué tan fundamentada está la respuesta en el contexto
- Similar a faithfulness

## H

**HNSW** (Hierarchical Navigable Small World)
- Algoritmo de índice vectorial muy popular
- Balance entre velocidad y precisión
- Usado en Weaviate, Qdrant, FAISS

**Hybrid Search**
- Combinación de dense y sparse retrieval
- Mejor de ambos mundos

**HyDE** (Hypothetical Document Embeddings)
- Técnica de generar documento hipotético y buscar con él
- Mejora retrieval en algunos casos

## I

**Index / Indexing**
- Estructura de datos para búsqueda eficiente
- Proceso de crear el índice

**IVF** (Inverted File Index)
- Algoritmo de índice vectorial basado en clustering
- Bueno para datasets muy grandes

## K

**k-NN** (k-Nearest Neighbors)
- Algoritmo para encontrar los K vecinos más cercanos
- Base de la búsqueda vectorial

**Knowledge Base**
- Base de conocimiento indexada
- Fuente de documentos para RAG

## L

**Latency** (Latencia)
- Tiempo de respuesta del sistema
- Métrica crítica para UX

**LLM** (Large Language Model)
- Modelo de lenguaje grande
- Ejemplos: GPT-4, Claude, Llama

**LoRA** (Low-Rank Adaptation)
- Técnica eficiente de fine-tuning
- Modifica solo parte del modelo

## M

**Metadata**
- Datos sobre los documentos (autor, fecha, categoría, etc.)
- Usados para filtrado y ranking

**MRR** (Mean Reciprocal Rank)
- Métrica de retrieval
- Posición del primer resultado relevante

**Multi-hop Query**
- Query que requiere información de múltiples fuentes
- Desafiante para RAG

## N

**NDCG** (Normalized Discounted Cumulative Gain)
- Métrica de calidad de ranking
- Considera relevancia gradual y posición

**Negative Sampling**
- Técnica de entrenamiento de embeddings
- Usa ejemplos negativos para mejorar discriminación

## O

**Overlap**
- Superposición entre chunks consecutivos
- Previene pérdida de información en fronteras

## P

**Precision@K**
- Métrica: proporción de resultados relevantes en top-K
- Mide calidad de retrieval

**Product Quantization (PQ)**
- Técnica de compresión de vectores
- Reduce uso de memoria 8-64x

**Prompt**
- Instrucciones y contexto enviados al LLM
- En RAG: incluye contexto recuperado

## Q

**Query**
- Pregunta o búsqueda del usuario
- Input del sistema RAG

**Query Expansion**
- Expandir query con términos relacionados
- Mejora recall

**Query Rewriting**
- Reformular query para mejor retrieval
- Puede usar LLM

## R

**RAG** (Retrieval-Augmented Generation)
- Técnica que combina retrieval + generation
- Mejora respuestas con información externa

**RAGAS**
- Framework de evaluación para RAG
- Métricas: faithfulness, relevancy, etc.

**Recall@K**
- Métrica: proporción de documentos relevantes encontrados
- Mide cobertura de retrieval

**Re-ranking**
- Re-ordenar resultados con modelo más preciso
- Segunda pasada después de retrieval inicial

**Retrieval**
- Primera fase de RAG: recuperar documentos relevantes
- Puede ser dense, sparse o híbrido

## S

**Semantic Search** (Búsqueda Semántica)
- Búsqueda basada en significado, no keywords
- Usa embeddings

**Sentence Transformers**
- Librería para generar embeddings de oraciones
- Open source, muy popular

**Sharding**
- Dividir índice en partes
- Mejora escalabilidad

**Similarity Metric** (Métrica de Similitud)
- Función para medir cercanía entre vectores
- Ejemplos: cosine, dot product, euclidean

**Sparse Retrieval**
- Búsqueda basada en keywords (BM25, TF-IDF)
- Complemento de dense retrieval

## T

**TF-IDF** (Term Frequency-Inverse Document Frequency)
- Algoritmo clásico de relevancia de términos
- Base de búsqueda por keywords

**Token**
- Unidad básica de texto para LLMs
- ~4 caracteres en inglés, ~2 en español

**Top-K**
- Los K mejores resultados
- Parámetro común en retrieval

## V

**Vector**
- Array de números que representa texto
- Producto de embedding

**Vector Database / Vector Store**
- Base de datos optimizada para vectores
- Ejemplos: Pinecone, Weaviate, Qdrant

**Vectorization**
- Proceso de convertir texto en vectores
- Sinónimo de embedding

## Z

**Zero-shot**
- Capacidad del modelo sin ejemplos de entrenamiento
- RAG es principalmente zero-shot

---

## Términos en Español vs Inglés

| Español | Inglés | Uso |
|---------|--------|-----|
| Fragmento | Chunk | Ambos comunes |
| Incrustación | Embedding | Preferir "embedding" |
| Recuperación | Retrieval | Preferir "retrieval" |
| Generación | Generation | Ambos OK |
| Consulta | Query | Preferir "query" |
| Similitud | Similarity | Ambos OK |
| Precisión | Precision | Ambos OK |
| Exhaustividad | Recall | Preferir "recall" |
| Base de conocimiento | Knowledge base | Ambos OK |

**Nota**: En el contexto técnico de RAG, muchos términos se usan en inglés incluso en documentación en español para mantener consistencia con la literatura técnica.

---

## Acrónimos Comunes

- **RAG**: Retrieval-Augmented Generation
- **LLM**: Large Language Model
- **NLP**: Natural Language Processing
- **QA**: Question Answering
- **IR**: Information Retrieval
- **ML**: Machine Learning
- **AI**: Artificial Intelligence
- **API**: Application Programming Interface
- **DB**: Database
- **k-NN**: k-Nearest Neighbors
- **HNSW**: Hierarchical Navigable Small World
- **IVF**: Inverted File Index
- **PQ**: Product Quantization
- **BM25**: Best Matching 25
- **TF-IDF**: Term Frequency-Inverse Document Frequency
- **NDCG**: Normalized Discounted Cumulative Gain
- **MRR**: Mean Reciprocal Rank
- **BERT**: Bidirectional Encoder Representations from Transformers
- **GPT**: Generative Pre-trained Transformer
- **FAISS**: Facebook AI Similarity Search

---

**[← Volver a Recursos](./README.md)**
