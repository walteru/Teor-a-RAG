# Recursos del Módulo 0: Introducción a RAG

## 📄 Papers Fundamentales

### Paper Original de RAG

**Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks** (2020)
- **Autores**: Patrick Lewis et al. (Facebook AI Research)
- **Link**: https://arxiv.org/abs/2005.11401
- **Por qué leerlo**: Define la arquitectura RAG original y demuestra mejoras significativas en tareas de QA
- **Conceptos clave**: Dense retrieval, end-to-end training

### Papers Importantes

**REALM: Retrieval-Augmented Language Model Pre-Training** (2020)
- **Link**: https://arxiv.org/abs/2002.08909
- **Aporte**: Pre-entrenamiento con retrieval integrado

**Atlas: Few-shot Learning with Retrieval Augmented Language Models** (2022)
- **Link**: https://arxiv.org/abs/2208.03299
- **Aporte**: RAG en contexto de few-shot learning

**Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection** (2023)
- **Link**: https://arxiv.org/abs/2310.11511
- **Aporte**: El modelo decide cuándo hacer retrieval y evalúa sus propias respuestas

---

## 📚 Artículos y Blogs Técnicos

### Arquitectura y Conceptos

1. **LangChain - What is RAG?**
   - https://python.langchain.com/docs/use_cases/question_answering/
   - Introducción clara con ejemplos prácticos

2. **Pinecone - Retrieval Augmented Generation**
   - https://www.pinecone.io/learn/retrieval-augmented-generation/
   - Explicación visual de la arquitectura

3. **AWS - RAG Architecture**
   - https://aws.amazon.com/what-is/retrieval-augmented-generation/
   - Perspectiva de implementación en producción

### RAG vs Fine-tuning

1. **When to Use RAG vs Fine-tuning**
   - https://www.databricks.com/blog/LLM-fine-tuning-vs-RAG
   - Comparación práctica con ejemplos

2. **The RAG vs Fine-tuning Debate**
   - https://towardsdatascience.com/rag-vs-finetuning-which-is-the-best-tool-to-boost-your-llm-application
   - Análisis de casos de uso

---

## 🎥 Videos Recomendados

### En Español

1. **¿Qué es RAG? Explicado en 10 minutos**
   - Canal: Dot CSV
   - Búsqueda: "RAG Retrieval Augmented Generation español"

2. **RAG desde Cero - Tutorial Completo**
   - Canal: Ringa Tech
   - Búsqueda: "RAG tutorial español"

### En Inglés

1. **RAG Explained - LangChain**
   - Canal: LangChain
   - URL: https://www.youtube.com/watch?v=T-D1OfcDW1M
   - Explicación oficial de LangChain

2. **Advanced RAG Techniques - Weaviate**
   - Canal: Weaviate
   - Explicación técnica profunda

---

## 💻 Repositorios de Código

### Implementaciones de Referencia

1. **LangChain RAG Tutorials**
   - https://github.com/langchain-ai/langchain
   - Ejemplos completos y actualizados

2. **LlamaIndex RAG Examples**
   - https://github.com/run-llama/llama_index
   - Framework especializado en RAG

3. **RAG from Scratch**
   - https://github.com/anthropics/anthropic-cookbook
   - Ejemplos de Anthropic sin frameworks

---

## 📊 Casos de Estudio Reales

### Empresas Usando RAG

1. **Notion AI**
   - **Aplicación**: Búsqueda y Q&A en workspace
   - **Learning**: Integración seamless en producto existente
   - **Artículo**: https://www.notion.so/blog/how-notion-ai-works

2. **GitHub Copilot Chat**
   - **Aplicación**: Asistente de código con contexto de repositorio
   - **Learning**: RAG para código en tiempo real

3. **Mendable**
   - **Aplicación**: Chatbot para documentación técnica
   - **Learning**: Especialización en docs técnicas
   - **Demo**: https://mendable.ai

4. **Glean**
   - **Aplicación**: Enterprise search con RAG
   - **Learning**: RAG multi-fuente (Slack, Drive, Notion, etc.)

---

## 🔧 Herramientas y Frameworks

### Para Experimentar

1. **LangChain**
   - Framework completo para aplicaciones LLM
   - Excelente para prototipos rápidos

2. **LlamaIndex**
   - Especializado en RAG
   - Muy bueno para indexación compleja

3. **Haystack**
   - Framework de NLP con foco en search
   - Bueno para RAG + búsqueda tradicional

### Vector Databases (veremos en Módulo 2)

- Pinecone
- Weaviate
- Qdrant
- ChromaDB
- FAISS

---

## 📈 Benchmarks y Evaluación

### Datasets para RAG

1. **Natural Questions**
   - https://ai.google.com/research/NaturalQuestions
   - Dataset de Google para QA

2. **MS MARCO**
   - https://microsoft.github.io/msmarco/
   - Benchmark de Microsoft para retrieval

3. **BEIR Benchmark**
   - https://github.com/beir-cellar/beir
   - Benchmark unificado para retrieval

---

## 🎯 Ejercicios Complementarios

### Conceptuales

1. **Análisis de Caso**
   - Elige una empresa que use RAG
   - Identifica: ¿Qué problema resuelven? ¿Por qué RAG y no fine-tuning?

2. **Diseño de Arquitectura**
   - Piensa en un caso de uso en tu empresa
   - Diseña la arquitectura RAG que usarías
   - Justifica cada decisión

### Prácticos (para próximos módulos)

1. **Comparación de Embeddings**
   - Probar diferentes modelos de embeddings
   - Medir calidad en tu dominio

2. **Benchmark de Vector DBs**
   - Comparar performance de diferentes bases vectoriales
   - Medir latencia y precisión

---

## 📖 Lecturas Avanzadas

### Para Profundizar

1. **The Illustrated Retrieval Transformer** (Blog)
   - Explicación visual de arquitecturas de retrieval

2. **Dense Passage Retrieval for Open-Domain Question Answering**
   - https://arxiv.org/abs/2004.04906
   - Fundamentos de dense retrieval

3. **ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction**
   - https://arxiv.org/abs/2004.12832
   - Técnica avanzada de retrieval

---

## 🔍 Glosario de Términos Clave

- **Retrieval**: Proceso de buscar información relevante
- **Augmentation**: Enriquecer el prompt con contexto recuperado
- **Generation**: Producir respuesta con el LLM
- **Embedding**: Representación vectorial de texto
- **Vector Database**: BD optimizada para búsqueda vectorial
- **Chunk**: Fragmento de documento
- **Dense Retrieval**: Búsqueda basada en embeddings
- **Sparse Retrieval**: Búsqueda basada en keywords (BM25, TF-IDF)
- **Hybrid Search**: Combinación de dense + sparse
- **Re-ranking**: Re-ordenar resultados para mejorar relevancia

---

## 🎓 Comunidades y Foros

### Donde Aprender y Compartir

1. **r/LocalLLaMA** (Reddit)
   - Comunidad activa sobre LLMs y RAG
   - Muchos experimentos y casos de uso

2. **LangChain Discord**
   - Canal específico de RAG
   - Ayuda de la comunidad

3. **Weaviate Slack**
   - Enfocado en vector databases
   - Casos de uso reales

4. **Stack Overflow**
   - Tag: `[retrieval-augmented-generation]`
   - Soluciones a problemas comunes

---

## 📅 Mantente Actualizado

### Newsletters Recomendados

1. **The Batch** (DeepLearning.AI)
   - Newsletter semanal de Andrew Ng
   - Cubre avances en AI/ML

2. **TLDR AI**
   - Resumen diario de noticias de AI
   - Incluye novedades en RAG

3. **Pinecone Newsletter**
   - Enfocado en vector search y RAG
   - Casos de uso y tutoriales

---

**[← Volver al Módulo 0](./README.md)** | **[Siguiente: Módulo 1 →](../01-embeddings/)**
