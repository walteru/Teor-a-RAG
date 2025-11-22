# Herramientas y Frameworks para RAG

## 🚀 Frameworks Completos de RAG

### LangChain
- **Website**: https://www.langchain.com/
- **GitHub**: https://github.com/langchain-ai/langchain
- **Descripción**: Framework completo para aplicaciones con LLMs
- **Características**:
  - Document loaders (PDF, CSV, Web, etc.)
  - Text splitters (chunking)
  - Vector store integrations
  - Chains y agents
  - Memory management
- **Cuándo usar**: Aplicaciones completas, prototipado rápido
- **Lenguaje**: Python, JavaScript

```python
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import Chroma
from langchain.embeddings import OpenAIEmbeddings

# Load → Split → Embed → Store
loader = PyPDFLoader("documento.pdf")
docs = loader.load()
splitter = RecursiveCharacterTextSplitter(chunk_size=500)
chunks = splitter.split_documents(docs)
vectorstore = Chroma.from_documents(chunks, OpenAIEmbeddings())
```

### LlamaIndex
- **Website**: https://www.llamaindex.ai/
- **GitHub**: https://github.com/run-llama/llama_index
- **Descripción**: Framework especializado en RAG e indexación
- **Características**:
  - Data connectors (100+)
  - Índices avanzados (tree, graph, keyword)
  - Query engines sofisticados
  - Evaluación integrada
- **Cuándo usar**: RAG complejo, indexación avanzada
- **Lenguaje**: Python

```python
from llama_index import VectorStoreIndex, SimpleDirectoryReader

documents = SimpleDirectoryReader('data/').load_data()
index = VectorStoreIndex.from_documents(documents)
query_engine = index.as_query_engine()
response = query_engine.query("¿Qué es RAG?")
```

### Haystack
- **Website**: https://haystack.deepset.ai/
- **GitHub**: https://github.com/deepset-ai/haystack
- **Descripción**: Framework NLP con foco en búsqueda y QA
- **Características**:
  - Pipelines configurables
  - Búsqueda híbrida nativa
  - Evaluación robusta
  - Integración con múltiples backends
- **Cuándo usar**: Búsqueda empresarial, NLP avanzado
- **Lenguaje**: Python

---

## 🗄️ Vector Databases

### Managed (Cloud)

#### Pinecone
- **Website**: https://www.pinecone.io/
- **Pricing**: Desde $70/mes
- **Características**:
  - Fully managed
  - Auto-scaling
  - Filtros por metadata
  - Alta performance
- **Pros**: ✅ Sin ops, ✅ Rápido
- **Cons**: ❌ Costo, ❌ Vendor lock-in

#### Weaviate Cloud
- **Website**: https://weaviate.io/
- **Pricing**: Desde $25/mes
- **Características**:
  - GraphQL API
  - Hybrid search nativo
  - Módulos de vectorización integrados
- **Pros**: ✅ Open source + cloud, ✅ Flexible
- **Cons**: 🤔 Curva de aprendizaje

#### Qdrant Cloud
- **Website**: https://qdrant.tech/
- **Pricing**: Desde $25/mes
- **Características**:
  - Filtros avanzados
  - Payload completo
  - API simple
- **Pros**: ✅ Rápido, ✅ Fácil de usar
- **Cons**: 🤔 Comunidad más pequeña

### Self-Hosted (Open Source)

#### Chroma
- **GitHub**: https://github.com/chroma-core/chroma
- **Pricing**: Gratis
- **Características**:
  - Embeddings automáticos
  - Python-first
  - Muy simple
- **Pros**: ✅ Perfecto para prototipos
- **Cons**: ⚠️ Menos maduro para producción

```python
import chromadb

client = chromadb.Client()
collection = client.create_collection("docs")
collection.add(
    documents=["doc1", "doc2"],
    ids=["id1", "id2"]
)
results = collection.query(query_texts=["query"], n_results=5)
```

#### FAISS (Facebook AI)
- **GitHub**: https://github.com/facebookresearch/faiss
- **Pricing**: Gratis
- **Características**:
  - Extremadamente rápido
  - Múltiples índices (HNSW, IVF, PQ)
  - GPU support
- **Pros**: ✅ Performance
- **Cons**: ❌ Solo librería (no DB completa)

```python
import faiss
import numpy as np

dimension = 768
index = faiss.IndexFlatL2(dimension)
index.add(vectors)
D, I = index.search(query_vector, k=10)
```

#### Milvus
- **Website**: https://milvus.io/
- **GitHub**: https://github.com/milvus-io/milvus
- **Pricing**: Gratis (cloud: Zilliz)
- **Características**:
  - Escalable
  - Múltiples índices
  - Hybrid search
- **Pros**: ✅ Enterprise-ready
- **Cons**: 🤔 Complejo de configurar

---

## 🤖 Modelos de Embeddings

### Open Source

#### Sentence Transformers
- **Website**: https://www.sbert.net/
- **GitHub**: https://github.com/UKPLab/sentence-transformers
- **Modelos populares**:
  - `all-MiniLM-L6-v2`: Rápido, 384 dims
  - `all-mpnet-base-v2`: Balance, 768 dims
  - `multilingual-e5-large`: Multilingüe, 1024 dims
- **Pricing**: Gratis

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')
embeddings = model.encode(["texto1", "texto2"])
```

#### BGE (BAAI General Embedding)
- **Hugging Face**: https://huggingface.co/BAAI
- **Modelos**:
  - `bge-small-en-v1.5`: Pequeño, eficiente
  - `bge-base-en-v1.5`: Balance
  - `bge-large-en-v1.5`: Máxima calidad
- **Características**: Optimizado para retrieval
- **Pricing**: Gratis

### Proprietary (APIs)

#### OpenAI Embeddings
- **Docs**: https://platform.openai.com/docs/guides/embeddings
- **Modelos**:
  - `text-embedding-3-small`: 1536 dims, $0.02/1M tokens
  - `text-embedding-3-large`: 3072 dims, $0.13/1M tokens
- **Pros**: ✅ Alta calidad, ✅ Fácil de usar
- **Cons**: ❌ Costo, ❌ API dependency

```python
from openai import OpenAI

client = OpenAI()
response = client.embeddings.create(
    model="text-embedding-3-small",
    input="texto a embedear"
)
embedding = response.data[0].embedding
```

#### Cohere Embed
- **Docs**: https://docs.cohere.com/docs/embeddings
- **Modelos**:
  - `embed-english-v3.0`
  - `embed-multilingual-v3.0`
- **Características**: Dimensiones configurables
- **Pricing**: $0.10/1M tokens

---

## 📊 Evaluación

### RAGAS
- **GitHub**: https://github.com/explodinggradients/ragas
- **Descripción**: Framework de evaluación para RAG
- **Métricas**:
  - Faithfulness
  - Answer Relevancy
  - Context Recall
  - Context Precision
- **Pricing**: Gratis

```python
from ragas import evaluate
from ragas.metrics import faithfulness, answer_relevancy

result = evaluate(
    dataset,
    metrics=[faithfulness, answer_relevancy]
)
```

### TruLens
- **Website**: https://www.trulens.org/
- **GitHub**: https://github.com/truera/trulens
- **Descripción**: Evaluación y monitoreo de LLMs
- **Características**:
  - Dashboard interactivo
  - Feedback functions
  - Trazabilidad completa
- **Pricing**: Gratis (open source)

---

## 🔧 Utilidades

### Document Loaders

#### Unstructured
- **GitHub**: https://github.com/Unstructured-IO/unstructured
- **Descripción**: Extracción de texto de múltiples formatos
- **Formatos**: PDF, Word, HTML, Markdown, Excel, etc.
- **Pricing**: Gratis (API: de pago)

```python
from unstructured.partition.auto import partition

elements = partition("documento.pdf")
text = "\n".join([e.text for e in elements])
```

#### PyPDF2, PDFMiner, Camelot
- **PyPDF2**: Básico, rápido
- **PDFMiner**: Mejor extracción de texto
- **Camelot**: Especializado en tablas

### Text Splitters

#### LangChain Text Splitters
- **Tipos**:
  - `RecursiveCharacterTextSplitter`: General purpose
  - `MarkdownTextSplitter`: Para Markdown
  - `PythonCodeTextSplitter`: Para código Python
- **Pricing**: Gratis

```python
from langchain.text_splitter import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
chunks = splitter.split_text(text)
```

### Re-rankers

#### Cohere Rerank
- **Docs**: https://docs.cohere.com/docs/reranking
- **Descripción**: API de re-ranking
- **Pricing**: $2.00/1000 searches

```python
import cohere

co = cohere.Client('api-key')
results = co.rerank(
    query=query,
    documents=docs,
    top_n=10
)
```

#### Cross-Encoders (Sentence Transformers)
- **Modelos**: `cross-encoder/ms-marco-MiniLM-L-6-v2`
- **Pricing**: Gratis

```python
from sentence_transformers import CrossEncoder

model = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')
scores = model.predict([(query, doc) for doc in docs])
```

---

## 🖥️ LLMs

### APIs

#### OpenAI
- **Modelos**: GPT-4, GPT-4 Turbo, GPT-3.5 Turbo
- **Pricing**: Desde $0.50/1M tokens (input)
- **Docs**: https://platform.openai.com/docs

#### Anthropic (Claude)
- **Modelos**: Claude 3.5 Sonnet, Claude 3 Opus
- **Pricing**: Desde $3/1M tokens
- **Docs**: https://docs.anthropic.com/

#### Google (Gemini)
- **Modelos**: Gemini 1.5 Pro, Gemini 1.5 Flash
- **Pricing**: Gratis tier disponible
- **Docs**: https://ai.google.dev/

### Open Source

#### Ollama
- **Website**: https://ollama.ai/
- **Descripción**: Ejecuta LLMs localmente
- **Modelos**: Llama 2, Mistral, Mixtral, etc.
- **Pricing**: Gratis

```bash
ollama run llama2
```

#### vLLM
- **GitHub**: https://github.com/vllm-project/vllm
- **Descripción**: Servidor de inferencia rápido
- **Características**: PagedAttention, batching
- **Pricing**: Gratis

---

## 🎯 Herramientas Especializadas

### Web Scraping

#### Firecrawl
- **Website**: https://firecrawl.dev/
- **Descripción**: Web scraping optimizado para LLMs
- **Pricing**: Freemium

#### Beautiful Soup + Playwright
- **Descripción**: Scraping tradicional
- **Pricing**: Gratis

### Observability

#### LangSmith
- **Website**: https://smith.langchain.com/
- **Descripción**: Debugging y monitoreo de LangChain
- **Pricing**: Freemium

#### Weights & Biases
- **Website**: https://wandb.ai/
- **Descripción**: ML Ops, tracking
- **Pricing**: Freemium

---

## 📦 All-in-One Solutions

### Verba (Weaviate)
- **GitHub**: https://github.com/weaviate/verba
- **Descripción**: RAG UI completo
- **Características**: Frontend + Backend integrado
- **Pricing**: Gratis

### Quivr
- **GitHub**: https://github.com/StanGirard/quivr
- **Descripción**: "Second brain" con RAG
- **Características**: Chat con documentos
- **Pricing**: Open source + cloud

### Danswer
- **GitHub**: https://github.com/danswer-ai/danswer
- **Descripción**: RAG empresarial
- **Características**: Multi-source, permisos
- **Pricing**: Open source + enterprise

---

## 🎓 Comparación Rápida

### Para Prototipar

1. **LangChain + ChromaDB + OpenAI**
   - Rápido, fácil, suficiente para demos

2. **LlamaIndex + FAISS + Sentence Transformers**
   - Gratis, local, buen performance

### Para Producción

1. **LangChain + Pinecone + OpenAI**
   - Managed, escalable, mínimo ops

2. **Custom + Qdrant + Cohere**
   - Balance costo/control

3. **Custom + FAISS + LLM local (vLLM)**
   - Máximo control, cero costo APIs

---

**[← Volver a Recursos](./README.md)**
