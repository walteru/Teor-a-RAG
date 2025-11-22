# Módulo 3: Chunking y Preprocesamiento

## 🎯 Objetivos del módulo

Al finalizar este módulo, comprenderás:

- ✅ Por qué el chunking es crítico para RAG
- ✅ Diferentes estrategias de chunking
- ✅ Tamaño óptimo de chunks según el caso de uso
- ✅ Técnicas de overlap y context preservation
- ✅ Preprocesamiento de diferentes tipos de documentos
- ✅ Metadata y enriquecimiento de chunks

---

## 📖 ¿Qué es Chunking?

El **chunking** es el proceso de dividir documentos largos en fragmentos más pequeños y manejables que puedan:
1. Caber en la ventana de contexto del modelo de embeddings
2. Ser lo suficientemente específicos para retrieval preciso
3. Mantener coherencia semántica

### El Problema

```
Documento largo (10,000 palabras)
        ↓
   ¿Cómo dividirlo?
        ↓
┌───────────────────┐
│ Chunks pequeños   │ → Más precisos pero pierden contexto
├───────────────────┤
│ Chunks grandes    │ → Más contexto pero menos precisos
└───────────────────┘
```

---

## 🔪 Estrategias de Chunking

### 1. **Fixed-Size Chunking** (Tamaño Fijo)

**Cómo funciona**: Divide por número fijo de caracteres/tokens

```python
def chunk_fixed_size(text, chunk_size=500, overlap=50):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end - overlap  # Overlap para contexto
    return chunks
```

**Pros**:
- ✅ Simple de implementar
- ✅ Predecible
- ✅ Rápido

**Cons**:
- ❌ Puede cortar en medio de oraciones
- ❌ No respeta estructura del documento

**Cuándo usar**: Texto homogéneo, prototipado rápido

### 2. **Semantic Chunking** (Semántico)

**Cómo funciona**: Divide basado en cambios de tema/significado

```python
# Usa embeddings para detectar cambios de tema
def chunk_semantic(sentences, threshold=0.5):
    chunks = []
    current_chunk = [sentences[0]]

    for i in range(1, len(sentences)):
        similarity = cosine_sim(
            embed(sentences[i-1]),
            embed(sentences[i])
        )
        if similarity < threshold:
            chunks.append(' '.join(current_chunk))
            current_chunk = [sentences[i]]
        else:
            current_chunk.append(sentences[i])

    return chunks
```

**Pros**:
- ✅ Chunks coherentes semánticamente
- ✅ Mejor calidad de retrieval

**Cons**:
- ❌ Más lento (requiere embeddings)
- ❌ Chunks de tamaño variable

**Cuándo usar**: Documentos técnicos, artículos largos

### 3. **Recursive Chunking** (Recursivo)

**Cómo funciona**: Divide por delimitadores jerárquicos

```python
separadores = [
    "\n\n\n",  # Secciones
    "\n\n",    # Párrafos
    "\n",      # Líneas
    ". ",      # Oraciones
    " "        # Palabras
]

def chunk_recursive(text, max_size=500, separadores=separadores):
    if len(text) <= max_size:
        return [text]

    # Intenta dividir por el primer separador
    for sep in separadores:
        if sep in text:
            parts = text.split(sep)
            chunks = []
            for part in parts:
                chunks.extend(chunk_recursive(part, max_size, separadores))
            return chunks

    # Si nada funciona, divide por tamaño fijo
    return chunk_fixed_size(text, max_size)
```

**Pros**:
- ✅ Respeta estructura del documento
- ✅ Balance entre precisión y coherencia

**Cons**:
- 🤔 Complejidad moderada

**Cuándo usar**: ⭐ Mejor opción general para la mayoría de casos

### 4. **Document Structure-Aware Chunking**

**Cómo funciona**: Usa la estructura inherente del documento

```python
# Para Markdown
def chunk_markdown(md_text):
    chunks = []
    current_section = []
    current_heading = ""

    for line in md_text.split('\n'):
        if line.startswith('#'):  # Nuevo heading
            if current_section:
                chunks.append({
                    'heading': current_heading,
                    'content': '\n'.join(current_section)
                })
            current_heading = line
            current_section = []
        else:
            current_section.append(line)

    return chunks

# Para HTML
from bs4 import BeautifulSoup

def chunk_html(html):
    soup = BeautifulSoup(html, 'html.parser')
    chunks = []

    for section in soup.find_all(['section', 'article', 'div']):
        heading = section.find(['h1', 'h2', 'h3'])
        chunks.append({
            'heading': heading.text if heading else '',
            'content': section.get_text()
        })

    return chunks
```

**Pros**:
- ✅ Preserva jerarquía del documento
- ✅ Metadata rica (headings, secciones)

**Cons**:
- ❌ Específico por tipo de documento

**Cuándo usar**: Documentación técnica, wikis, artículos estructurados

---

## 📏 Tamaño Óptimo de Chunks

### Factores a Considerar

1. **Límites del modelo de embeddings**
   - Sentence Transformers: ~256-512 tokens
   - OpenAI: ~8191 tokens

2. **Context window del LLM**
   - GPT-4: 128K tokens
   - Claude: 200K tokens
   - Pero no quieres usar todo el contexto!

3. **Naturaleza de las queries**
   - Queries específicas → chunks pequeños (200-400 tokens)
   - Queries amplias → chunks grandes (500-1000 tokens)

### Recomendaciones por Caso de Uso

| Caso de Uso | Tamaño de Chunk | Overlap | Estrategia |
|-------------|-----------------|---------|------------|
| **Código** | 100-200 líneas | 20 líneas | Por función/clase |
| **Documentación técnica** | 300-500 tokens | 50 tokens | Recursive |
| **Artículos/blogs** | 400-600 tokens | 100 tokens | Semantic |
| **FAQs** | 1 pregunta-respuesta | 0 | Por ítem |
| **Libros** | 500-800 tokens | 100 tokens | Por sección/párrafo |
| **Contratos legales** | Por cláusula | 0 | Structure-aware |

---

## 🔗 Overlap: Preservando Contexto

### ¿Por qué usar overlap?

```
Chunk 1: [...] El sistema RAG es muy eficiente. |
                                                  | Overlap
Chunk 2:             | El sistema RAG es muy eficiente. Combina retrieval [...]
```

**Ventajas**:
- ✅ No se pierde información en las fronteras
- ✅ Queries que caen en los bordes encuentran resultados

**Trade-off**:
- ⚠️ Más storage (chunks duplicados parcialmente)
- ⚠️ Puede generar resultados redundantes

**Recomendación**: 10-20% de overlap

```python
chunk_size = 500
overlap = int(chunk_size * 0.15)  # 15% overlap = 75 chars
```

---

## 🏷️ Metadata y Enriquecimiento

### Metadata Esencial

```python
chunk = {
    'content': "El texto del chunk...",
    'metadata': {
        # Básico
        'doc_id': 'doc_123',
        'chunk_id': 5,
        'total_chunks': 20,

        # Contexto
        'heading': 'Arquitectura de RAG',
        'section': 'Módulo 1',

        # Para filtrado
        'category': 'tecnología',
        'author': 'Juan Pérez',
        'date': '2024-11-20',
        'language': 'es',

        # Para ranking
        'position_in_doc': 0.25,  # 25% del documento

        # Trazabilidad
        'source_file': 'docs/rag.md',
        'url': 'https://...'
    }
}
```

### Enriquecimiento Avanzado

```python
# 1. Agregar contexto de chunks vecinos
chunk['prev_chunk_summary'] = summarize(chunks[i-1])
chunk['next_chunk_summary'] = summarize(chunks[i+1])

# 2. Extraer entidades
chunk['entities'] = extract_entities(chunk['content'])
# → ['RAG', 'Python', 'embeddings']

# 3. Generar resumen
chunk['summary'] = generate_summary(chunk['content'])

# 4. Detectar idioma
chunk['language'] = detect_language(chunk['content'])

# 5. Keywords
chunk['keywords'] = extract_keywords(chunk['content'])
```

---

## 📄 Preprocesamiento por Tipo de Documento

### PDFs

```python
import PyPDF2
from pdfminer.high_level import extract_text

def process_pdf(pdf_path):
    # Extraer texto
    text = extract_text(pdf_path)

    # Limpiar
    text = clean_pdf_artifacts(text)  # Quitar headers, footers, números de página

    # Chunks
    chunks = chunk_recursive(text)

    return chunks
```

**Desafíos**:
- Tablas (usar camelot o tabula)
- Imágenes (OCR con tesseract)
- Columnas múltiples
- Headers/footers repetidos

### Código Fuente

```python
import ast  # Para Python

def chunk_python_code(code):
    tree = ast.parse(code)
    chunks = []

    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            chunk = {
                'type': 'function' if isinstance(node, ast.FunctionDef) else 'class',
                'name': node.name,
                'code': ast.get_source_segment(code, node),
                'docstring': ast.get_docstring(node)
            }
            chunks.append(chunk)

    return chunks
```

### Excel/CSV

```python
import pandas as pd

def chunk_tabular_data(csv_path, rows_per_chunk=50):
    df = pd.read_csv(csv_path)
    chunks = []

    for i in range(0, len(df), rows_per_chunk):
        chunk_df = df[i:i+rows_per_chunk]

        # Convertir a texto descriptivo
        text = f"Datos de {csv_path}:\n"
        text += f"Columnas: {', '.join(df.columns)}\n"
        text += chunk_df.to_string()

        chunks.append(text)

    return chunks
```

### Web Scraping

```python
from bs4 import BeautifulSoup
import requests

def chunk_webpage(url):
    html = requests.get(url).text
    soup = BeautifulSoup(html, 'html.parser')

    # Remover elementos no deseados
    for tag in soup(['script', 'style', 'nav', 'footer']):
        tag.decompose()

    # Extraer por secciones
    chunks = []
    for article in soup.find_all(['article', 'section', 'main']):
        chunks.append({
            'content': article.get_text(strip=True),
            'url': url,
            'heading': article.find(['h1', 'h2']).text if article.find(['h1', 'h2']) else ''
        })

    return chunks
```

---

## 💡 Mejores Prácticas

### 1. ✅ Experimenta con Tamaños

```python
# Prueba diferentes tamaños y mide recall
sizes = [200, 400, 600, 800]
for size in sizes:
    chunks = chunk_text(doc, size)
    recall = evaluate_retrieval(chunks, test_queries)
    print(f"Size {size}: Recall {recall}")
```

### 2. ✅ Preserva Estructura en Metadata

```python
# Mantén jerarquía
chunk['metadata'] = {
    'chapter': 'Introducción a RAG',
    'section': '1.2 Arquitectura',
    'subsection': 'Componentes'
}
```

### 3. ✅ Normaliza Texto

```python
def normalize_text(text):
    # Quitar espacios extras
    text = re.sub(r'\s+', ' ', text)

    # Normalizar unicode
    text = unicodedata.normalize('NFKC', text)

    # Quitar caracteres de control
    text = ''.join(c for c in text if unicodedata.category(c)[0] != 'C')

    return text.strip()
```

### 4. ✅ Usa Herramientas Especializadas

```python
# LangChain text splitters
from langchain.text_splitter import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50,
    separators=["\n\n", "\n", ". ", " ", ""]
)

chunks = splitter.split_text(text)

# LlamaIndex
from llama_index import SimpleDirectoryReader, VectorStoreIndex
documents = SimpleDirectoryReader('docs/').load_data()
index = VectorStoreIndex.from_documents(documents)
```

---

## 🧪 Ejemplo Práctico

Ver: [ejemplos/chunking_strategies.py](./ejemplos/chunking_strategies.py)

---

## 🎓 Resumen del Módulo

Has aprendido:

✅ Chunking es crítico para retrieval de calidad
✅ Recursive chunking es la mejor estrategia general
✅ Tamaño óptimo: 400-600 tokens con 10-20% overlap
✅ Metadata rica mejora filtrado y ranking
✅ Cada tipo de documento requiere preprocesamiento específico

---

**[← Módulo 2: Vector Databases](../02-bases-vectoriales/)** | **[Siguiente: Módulo 4 - Retrieval →](../04-retrieval/)**
