# 🎯 Roadmap RAG: Generación Aumentada por Recuperación

## 📋 Sobre este repositorio

Este repositorio es una guía completa para comprender los **fundamentos de los sistemas RAG** (Retrieval-Augmented Generation). Está diseñado para profesionales con conocimientos básicos en LLMs, IA y Python que buscan implementar soluciones de valor empresarial.

El enfoque es **aprender las bases fundamentales** en lugar de depender de herramientas específicas, permitiéndote adaptar estos conocimientos a cualquier framework o tecnología emergente.

---

## 🗺️ Roadmap de Aprendizaje

```mermaid
graph TD
    A[🚀 Inicio] --> B[Módulo 0: Introducción a RAG]
    B --> C[Módulo 1: Embeddings y Representación Vectorial]
    C --> D[Módulo 2: Bases de Datos Vectoriales]
    D --> E[Módulo 3: Chunking y Preprocesamiento]
    E --> F[Módulo 4: Técnicas de Retrieval]
    F --> G[Módulo 5: Prompting y Contextualización]
    G --> H[Módulo 6: Evaluación de Sistemas RAG]
    H --> I[Módulo 7: Optimización]
    I --> J[Módulo 8: Fine-tuning*]
    J --> K[✅ RAG Professional]

    style A fill:#4CAF50
    style K fill:#2196F3
    style J fill:#FFC107
```

> **Nota**: *El módulo 8 de Fine-tuning se incluye como referencia, pero no se desarrolla en profundidad en esta guía.

---

## 📚 Estructura del Roadmap

### [Módulo 0: Introducción a RAG](./modulos/00-introduccion/)
**Duración estimada**: 2-3 horas
- ¿Qué es RAG y por qué es importante?
- Arquitectura básica de un sistema RAG
- Casos de uso profesionales
- RAG vs Fine-tuning: cuándo usar cada uno

### [Módulo 1: Embeddings y Representación Vectorial](./modulos/01-embeddings/)
**Duración estimada**: 4-6 horas
- Fundamentos de embeddings
- Modelos de embeddings (sentence transformers, OpenAI, etc.)
- Espacios vectoriales y similitud semántica
- Hands-on: Generando y comparando embeddings

### [Módulo 2: Bases de Datos Vectoriales](./modulos/02-bases-vectoriales/)
**Duración estimada**: 4-6 horas
- Introducción a vector databases
- Tipos de índices (HNSW, IVF, Product Quantization)
- Comparativa de soluciones (Pinecone, Weaviate, Qdrant, ChromaDB, FAISS)
- Hands-on: Implementando búsqueda vectorial

### [Módulo 3: Chunking y Preprocesamiento](./modulos/03-chunking/)
**Duración estimada**: 3-5 horas
- Estrategias de chunking (fijo, semántico, recursivo)
- Overlap y context windows
- Procesamiento de diferentes tipos de documentos
- Metadatos y enriquecimiento
- Hands-on: Técnicas avanzadas de chunking

### [Módulo 4: Técnicas de Retrieval](./modulos/04-retrieval/)
**Duración estimada**: 5-7 horas
- Dense retrieval (embeddings)
- Sparse retrieval (BM25, TF-IDF)
- Hybrid search
- Re-ranking y filtrado
- Hands-on: Implementando diferentes estrategias

### [Módulo 5: Prompting y Contextualización](./modulos/05-prompting/)
**Duración estimada**: 3-5 horas
- Construcción del contexto para el LLM
- Técnicas de prompting para RAG
- Manejo de contextos largos
- Chain-of-thought en RAG
- Hands-on: Optimizando prompts para RAG

### [Módulo 6: Evaluación de Sistemas RAG](./modulos/06-evaluacion/)
**Duración estimada**: 4-6 horas
- Métricas de retrieval (Precision, Recall, MRR, NDCG)
- Métricas de generación (Faithfulness, Relevance)
- Frameworks de evaluación (RAGAS, TruLens)
- Testing y benchmarking
- Hands-on: Evaluando tu sistema RAG

### [Módulo 7: Optimización](./modulos/07-optimizacion/)
**Duración estimada**: 4-6 horas
- Performance y latencia
- Caché y estrategias de optimización
- Costos y escalabilidad
- Monitoreo en producción
- Hands-on: Optimizando un sistema RAG real

### [Módulo 8: Fine-tuning](./modulos/08-fine-tuning/)
**Referencia**
- Cuándo considerar fine-tuning de embeddings
- Cuándo fine-tunear el LLM
- Recursos y referencias adicionales

---

## 🎯 Objetivos de Aprendizaje

Al completar este roadmap, serás capaz de:

✅ Comprender la arquitectura completa de un sistema RAG
✅ Implementar sistemas RAG desde cero sin depender de frameworks
✅ Elegir las técnicas correctas según el caso de uso
✅ Evaluar y optimizar sistemas RAG en producción
✅ Tomar decisiones informadas sobre herramientas y tecnologías
✅ Resolver problemas comunes en implementaciones reales

---

## 🛠️ Requisitos Previos

Antes de comenzar, debes tener conocimientos de:

- **Python**: Nivel intermedio (funciones, clases, manejo de librerías)
- **LLMs**: Conceptos básicos de modelos de lenguaje
- **APIs**: Consumo de APIs REST
- **IA/ML**: Conceptos básicos de machine learning

---

## 📖 Cómo usar este roadmap

### Ruta de Aprendizaje Recomendada

1. **Lee la teoría** de cada módulo
2. **Analiza los ejemplos** de código
3. **Completa los ejercicios** prácticos
4. **Revisa los casos de uso** reales
5. **Consulta las referencias** adicionales

### Estructura de cada módulo

```
modulos/XX-nombre/
├── README.md           # Teoría y conceptos
├── ejemplos/           # Código de ejemplo
├── ejercicios/         # Ejercicios prácticos
├── casos-uso/          # Casos reales
└── recursos.md         # Papers y referencias
```

---

## 🌟 Casos de Estudio

Encontrarás implementaciones completas en la carpeta [`/casos-estudio`](./casos-estudio/):

- Sistema de Q&A sobre documentación técnica
- Chatbot con conocimiento empresarial
- Asistente de análisis de contratos
- Motor de búsqueda semántica

---

## 📚 Recursos Adicionales

- [Papers fundamentales](./recursos/papers.md)
- [Herramientas y frameworks](./recursos/herramientas.md)
- [Glosario de términos](./recursos/glosario.md)

---

## 🤝 Contribuciones

Este es un proyecto educativo en construcción. Si encuentras errores, tienes sugerencias o quieres contribuir con ejemplos, ¡las contribuciones son bienvenidas!

---

## 📄 Licencia

Este proyecto está bajo licencia MIT. Siéntete libre de usar, modificar y compartir el contenido.

---

## 🚀 ¡Comienza ahora!

**Paso siguiente**: [Módulo 0 - Introducción a RAG](./modulos/00-introduccion/)

---

*Última actualización: Noviembre 2025*
