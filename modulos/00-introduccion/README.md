# Módulo 0: Introducción a RAG

## 🎯 Objetivos del módulo

Al finalizar este módulo, comprenderás:

- ✅ Qué es RAG y cómo funciona
- ✅ La arquitectura básica de un sistema RAG
- ✅ Diferencias entre RAG y Fine-tuning
- ✅ Casos de uso profesionales donde RAG es la solución óptima
- ✅ Limitaciones y desafíos de RAG

---

## 📖 ¿Qué es RAG?

**RAG** (Retrieval-Augmented Generation) es una técnica que combina la **recuperación de información** con la **generación de texto** mediante LLMs. En lugar de depender únicamente del conocimiento interno del modelo, RAG busca información relevante en una base de conocimiento externa y la usa como contexto para generar respuestas más precisas y actualizadas.

### El problema que resuelve RAG

Los LLMs tradicionales tienen limitaciones importantes:

1. **Conocimiento estático**: Entrenados hasta una fecha de corte
2. **Alucinaciones**: Pueden inventar información que suena plausible pero es falsa
3. **Sin acceso a datos privados**: No conocen información específica de tu empresa
4. **Contexto limitado**: Aunque tengan ventanas grandes, no pueden "recordar" todo

**RAG soluciona estos problemas** al:

- ✅ Proporcionar información actualizada y específica
- ✅ Reducir alucinaciones con datos verificables
- ✅ Integrar conocimiento privado/empresarial
- ✅ Citar fuentes y ser transparente sobre el origen de la información

---

## 🏗️ Arquitectura de un Sistema RAG

Un sistema RAG típico tiene **tres componentes principales**:

```mermaid
graph LR
    A[Usuario] -->|Query| B[Sistema RAG]
    B --> C[1. Retrieval]
    B --> D[2. Augmentation]
    B --> E[3. Generation]

    C -->|Documentos relevantes| D
    D -->|Contexto enriquecido| E
    E -->|Respuesta| A

    F[(Base de Conocimiento)] --> C
    G[LLM] --> E
```

### 1️⃣ Retrieval (Recuperación)

**Objetivo**: Encontrar la información más relevante para responder la consulta del usuario.

**Proceso**:
```
Query del usuario → Conversión a embedding → Búsqueda en vector DB → Top K documentos
```

**Ejemplo**:
- **Query**: "¿Cuál es nuestra política de vacaciones?"
- **Retrieval**: Busca en la base de documentos y recupera las 3 secciones más relevantes del manual de empleados

### 2️⃣ Augmentation (Aumento/Enriquecimiento)

**Objetivo**: Combinar la query original con el contexto recuperado.

**Proceso**:
```python
contexto = documentos_recuperados
prompt_final = f"""
Contexto: {contexto}

Pregunta: {query_usuario}

Responde basándote únicamente en el contexto proporcionado.
"""
```

### 3️⃣ Generation (Generación)

**Objetivo**: Generar una respuesta usando el LLM con el contexto enriquecido.

**Proceso**:
```
Prompt enriquecido → LLM → Respuesta final
```

---

## 🔄 Flujo Completo de RAG

### Fase 1: Indexación (se hace una vez o periódicamente)

```mermaid
graph TD
    A[Documentos Fuente] --> B[Chunking]
    B --> C[Generación de Embeddings]
    C --> D[(Vector Database)]

    style A fill:#e3f2fd
    style D fill:#c8e6c9
```

1. **Recopilación**: Documentos, PDFs, páginas web, bases de datos
2. **Procesamiento**: Limpieza y estructuración
3. **Chunking**: División en fragmentos manejables
4. **Embedding**: Conversión a vectores numéricos
5. **Almacenamiento**: Guardar en base de datos vectorial

### Fase 2: Query (en tiempo real)

```mermaid
graph TD
    A[Query Usuario] --> B[Embedding de Query]
    B --> C[Búsqueda en Vector DB]
    C --> D[Documentos Relevantes]
    D --> E[Construcción de Prompt]
    E --> F[LLM]
    F --> G[Respuesta]

    style A fill:#fff3e0
    style G fill:#c8e6c9
```

1. **Query**: Usuario hace una pregunta
2. **Embedding**: Convertir query a vector
3. **Búsqueda**: Encontrar documentos similares
4. **Ranking**: Ordenar por relevancia
5. **Contexto**: Construir prompt con top K resultados
6. **Generación**: LLM produce respuesta
7. **Respuesta**: Entregar al usuario

---

## 🆚 RAG vs Fine-tuning

### ¿Cuándo usar RAG?

✅ **USA RAG cuando**:
- Necesitas información actualizada frecuentemente
- Trabajas con datos privados/empresariales
- Requieres citas y trazabilidad de fuentes
- El conocimiento cambia regularmente
- Necesitas transparencia en las respuestas
- Presupuesto limitado para entrenar modelos
- Tiempo de implementación corto

📊 **Ejemplos**:
- Chatbot de soporte con documentación técnica
- Q&A sobre políticas empresariales
- Análisis de contratos legales
- Búsqueda en base de conocimiento

### ¿Cuándo usar Fine-tuning?

✅ **USA Fine-tuning cuando**:
- Necesitas cambiar el estilo o tono del modelo
- Quieres que el modelo aprenda patrones específicos
- El dominio requiere vocabulario muy especializado
- Necesitas mejor rendimiento en tareas muy específicas
- El conocimiento es estático y no cambia

📊 **Ejemplos**:
- Modelo para generar código en un framework específico
- Adaptar tono para marca empresarial
- Mejorar performance en dominio médico/legal

### Comparación directa

| Aspecto | RAG | Fine-tuning |
|---------|-----|-------------|
| **Actualización** | Inmediata (actualiza la BD) | Requiere re-entrenar |
| **Costo** | Bajo-Medio | Alto |
| **Tiempo implementación** | Días-Semanas | Semanas-Meses |
| **Transparencia** | Alta (cita fuentes) | Baja (caja negra) |
| **Precisión factual** | Alta (datos verificables) | Variable |
| **Personalización** | Media | Alta |
| **Mantenimiento** | Fácil | Complejo |

### ¿Pueden combinarse?

**¡SÍ!** De hecho, la combinación es poderosa:

1. **Fine-tune** para adaptar tono/estilo
2. **RAG** para proporcionar información actualizada

---

## 💼 Casos de Uso Profesionales

### 1. Asistente de Documentación Técnica

**Problema**: Developers pierden tiempo buscando en documentación extensa

**Solución RAG**:
- Indexa toda la documentación técnica
- Responde preguntas con ejemplos de código
- Cita la sección exacta de la documentación

**Beneficio**: Reduce tiempo de búsqueda en 70%

### 2. Chatbot de Soporte al Cliente

**Problema**: Agentes necesitan consultar múltiples bases de conocimiento

**Solución RAG**:
- Unifica FAQs, manuales, políticas
- Proporciona respuestas consistentes
- Actualizable sin reentrenar

**Beneficio**: Mejora tiempo de respuesta y satisfacción del cliente

### 3. Análisis de Contratos Legales

**Problema**: Revisar contratos manualmente es lento y propenso a errores

**Solución RAG**:
- Indexa contratos, jurisprudencia, normativas
- Identifica cláusulas relevantes
- Compara con estándares de la industria

**Beneficio**: Reduce tiempo de revisión en 60%

### 4. Knowledge Management Empresarial

**Problema**: Información dispersa en emails, docs, wikis, Slack

**Solución RAG**:
- Centraliza todo el conocimiento empresarial
- Búsqueda semántica cross-platform
- Encuentra expertise por persona/departamento

**Beneficio**: Empleados encuentran información 3x más rápido

---

## ⚠️ Limitaciones y Desafíos de RAG

### Desafíos Técnicos

1. **Calidad del Retrieval**
   - Problema: Documentos irrelevantes generan respuestas incorrectas
   - Solución: Mejores embeddings, hybrid search, re-ranking

2. **Chunking Óptimo**
   - Problema: Chunks muy grandes/pequeños afectan la calidad
   - Solución: Estrategias adaptativas de chunking

3. **Context Window Limits**
   - Problema: LLMs tienen límite de tokens
   - Solución: Selección inteligente de top K, summarization

4. **Latencia**
   - Problema: Búsqueda + generación puede ser lenta
   - Solución: Caché, optimización de índices, paralelización

### Limitaciones Conceptuales

1. **No puede razonar sobre información no indexada**
2. **Depende de la calidad de los documentos fuente**
3. **Puede tener problemas con preguntas multi-hop** (requieren conectar información de múltiples fuentes)
4. **Costos de inferencia** (llamadas al LLM + vector DB)

---

## 🎓 Próximos Pasos

Ahora que comprendes qué es RAG y cuándo usarlo, en los siguientes módulos profundizaremos en cada componente:

1. **[Módulo 1: Embeddings](../01-embeddings/)** - Cómo convertir texto en vectores
2. **[Módulo 2: Vector Databases](../02-bases-vectoriales/)** - Dónde almacenar y buscar
3. **[Módulo 3: Chunking](../03-chunking/)** - Cómo dividir documentos
4. **[Módulo 4: Retrieval](../04-retrieval/)** - Técnicas avanzadas de búsqueda
5. **[Módulo 5: Prompting](../05-prompting/)** - Optimizar la generación
6. **[Módulo 6: Evaluación](../06-evaluacion/)** - Medir calidad del sistema
7. **[Módulo 7: Optimización](../07-optimizacion/)** - Mejorar performance

---

## 📚 Recursos Adicionales

Ver [recursos.md](./recursos.md) para:
- Papers fundamentales sobre RAG
- Casos de estudio reales
- Videos y tutoriales recomendados

---

**[← Volver al Roadmap](../../README.md)** | **[Siguiente: Módulo 1 - Embeddings →](../01-embeddings/)**
