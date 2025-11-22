# Papers Fundamentales de RAG

## 📄 Papers Fundacionales

### RAG (Retrieval-Augmented Generation)

**Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks** (2020)
- **Autores**: Patrick Lewis, Ethan Perez, Aleksandra Piktus, et al. (Facebook AI)
- **Link**: https://arxiv.org/abs/2005.11401
- **Importancia**: Paper original que define RAG
- **Conceptos clave**:
  - Arquitectura RAG (retriever + generator)
  - Fine-tuning end-to-end
  - Mejoras en QA, fact verification, etc.

### REALM

**REALM: Retrieval-Augmented Language Model Pre-Training** (2020)
- **Autores**: Kelvin Guu, Kenton Lee, et al. (Google Research)
- **Link**: https://arxiv.org/abs/2002.08909
- **Importancia**: Pre-entrenamiento con retrieval
- **Conceptos clave**:
  - Retrieval durante pre-training
  - Masking de entidades para aprender a recuperar

---

## 🔍 Embeddings y Retrieval

### Dense Retrieval

**Dense Passage Retrieval for Open-Domain Question Answering** (2020)
- **Autores**: Vladimir Karpukhin, et al. (Facebook AI)
- **Link**: https://arxiv.org/abs/2004.04906
- **Importancia**: Fundamento de dense retrieval con embeddings
- **Conceptos clave**:
  - Bi-encoder para query y documentos
  - Entrenamiento con negative sampling

### Sentence Transformers

**Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks** (2019)
- **Autores**: Nils Reimers, Iryna Gurevych
- **Link**: https://arxiv.org/abs/1908.10084
- **Importancia**: Embeddings eficientes de oraciones
- **Conceptos clave**:
  - Siamese networks
  - Pooling strategies

### ColBERT

**ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction** (2020)
- **Autores**: Omar Khattab, Matei Zaharia (Stanford)
- **Link**: https://arxiv.org/abs/2004.12832
- **Importancia**: Balance entre dense y sparse retrieval
- **Conceptos clave**:
  - Late interaction mechanism
  - Token-level matching

---

## 🚀 RAG Avanzado

### Self-RAG

**Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection** (2023)
- **Autores**: Akari Asai, et al.
- **Link**: https://arxiv.org/abs/2310.11511
- **Importancia**: RAG adaptativo con auto-reflexión
- **Conceptos clave**:
  - El modelo decide cuándo hacer retrieval
  - Auto-evaluación de respuestas
  - Reflection tokens

### FLARE

**Active Retrieval Augmented Generation** (2023)
- **Autores**: Zhengbao Jiang, et al.
- **Link**: https://arxiv.org/abs/2305.06983
- **Importancia**: Retrieval iterativo durante generación
- **Conceptos clave**:
  - Forward-looking active retrieval
  - Retrieval basado en incertidumbre

### RAG-Fusion

**Forget RAG, the Future is RAG-Fusion** (2023)
- **Link**: https://arxiv.org/abs/2402.03367
- **Importancia**: Combina múltiples queries
- **Conceptos clave**:
  - Multi-query generation
  - Reciprocal rank fusion

---

## 📊 Evaluación

### BEIR Benchmark

**BEIR: A Heterogeneous Benchmark for Zero-shot Evaluation of Information Retrieval Models** (2021)
- **Link**: https://arxiv.org/abs/2104.08663
- **Importancia**: Benchmark estándar para retrieval
- **Dataset**: https://github.com/beir-cellar/beir

### RAGAS

**RAGAS: Automated Evaluation of Retrieval Augmented Generation** (2023)
- **Link**: https://arxiv.org/abs/2309.15217
- **Importancia**: Framework de evaluación para RAG
- **Métricas**: Faithfulness, Relevance, Context Recall/Precision

---

## 🎯 Técnicas Específicas

### Query Expansion

**Document Expansion by Query Prediction** (2019)
- **Link**: https://arxiv.org/abs/1904.08375
- **Importancia**: Expansión de documentos con queries sintéticas

### HyDE

**Precise Zero-Shot Dense Retrieval without Relevance Labels** (2022)
- **Autores**: Luyu Gao, et al.
- **Link**: https://arxiv.org/abs/2212.10496
- **Importancia**: Hypothetical Document Embeddings
- **Concepto**: Generar documento hipotético y buscar con él

### Contextual Retrieval

**Contextual Retrieval** (Anthropic, 2024)
- **Link**: https://www.anthropic.com/news/contextual-retrieval
- **Importancia**: Añadir contexto a chunks antes de embedding
- **Resultado**: Mejora recall en 5-10%

---

## 🏗️ Arquitecturas

### LangChain Papers

**LangChain: Building applications with LLMs through composability**
- **Docs**: https://python.langchain.com/docs/get_started/introduction
- **Importancia**: Framework completo para RAG

### LlamaIndex Papers

**LlamaIndex: A Data Framework for LLM Applications**
- **Docs**: https://docs.llamaindex.ai/
- **Importancia**: Especializado en RAG e indexación

---

## 📚 Surveys y Reviews

### RAG Survey

**Retrieval-Augmented Generation for Large Language Models: A Survey** (2024)
- **Link**: https://arxiv.org/abs/2312.10997
- **Importancia**: Overview completo de técnicas RAG
- **Contenido**: Taxonomía, técnicas, aplicaciones, desafíos

### Prompt Engineering

**Prompt Engineering Guide**
- **Link**: https://www.promptingguide.ai/
- **Importancia**: Guía completa de prompting para LLMs

---

## 🔬 Papers Avanzados

### Multi-hop Reasoning

**Baleen: Robust Multi-Hop Reasoning at Scale via Condensed Retrieval** (2021)
- **Link**: https://arxiv.org/abs/2101.00436
- **Importancia**: RAG para preguntas multi-hop

### Long Context

**Lost in the Middle: How Language Models Use Long Contexts** (2023)
- **Link**: https://arxiv.org/abs/2307.03172
- **Importancia**: LLMs prestan más atención al inicio/final del contexto
- **Implicación**: Ordenamiento de documentos importa

### Chunking Strategies

**The Power of Noise: Redefining Retrieval for RAG Systems** (2024)
- **Link**: https://arxiv.org/abs/2401.14887
- **Importancia**: Análisis de estrategias de chunking

---

## 🛠️ Técnicas de Optimización

### Caching

**Prompt Cache: Modular Attention Reuse for Low-Latency Inference** (2023)
- **Link**: https://arxiv.org/abs/2311.04934
- **Importancia**: Caché para reducir latencia

### Compression

**LLMLingua: Compressing Prompts for Accelerated Inference** (2023)
- **Link**: https://arxiv.org/abs/2310.05736
- **Importancia**: Compresión de prompts para reducir tokens

---

## 📖 Organizados por Tema

### Por Módulo del Roadmap

**Módulo 1: Embeddings**
- Sentence-BERT
- Dense Passage Retrieval
- ColBERT

**Módulo 2: Vector Databases**
- HNSW (Malkov & Yashunin, 2018)
- Product Quantization (Jegou et al., 2011)
- FAISS (Johnson et al., 2017)

**Módulo 3: Chunking**
- Semantic Text Segmentation
- The Power of Noise

**Módulo 4: Retrieval**
- BM25 (Robertson & Zaragoza, 2009)
- Hybrid Search
- Re-ranking with Cross-Encoders

**Módulo 5: Prompting**
- Chain-of-Thought Prompting
- Few-Shot Learning
- Lost in the Middle

**Módulo 6: Evaluación**
- BEIR Benchmark
- RAGAS
- Information Retrieval Metrics

**Módulo 7: Optimización**
- Prompt Caching
- LLMLingua
- Efficient Transformers

---

## 🔗 Recursos Adicionales

### Repositories de Papers

1. **RAG Papers Collection**
   - https://github.com/hwchase17/rag-papers
   - Colección curada de papers sobre RAG

2. **Awesome RAG**
   - https://github.com/awesome-rag/awesome-rag
   - Lista de recursos sobre RAG

3. **Papers with Code - RAG**
   - https://paperswithcode.com/task/retrieval-augmented-generation
   - Papers con implementaciones

### Newsletters

1. **The Batch (DeepLearning.AI)**
   - https://www.deeplearning.ai/the-batch/
   - Newsletter semanal sobre AI/ML

2. **Import AI**
   - https://jack-clark.net/
   - Resumen semanal de papers de AI

---

**[← Volver a Recursos](./README.md)**
