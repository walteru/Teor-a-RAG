# Módulo 8: Fine-tuning (Referencia)

## 📌 Nota Importante

Este módulo **NO** desarrolla en profundidad el fine-tuning, sino que sirve como **referencia** sobre cuándo considerar esta técnica en el contexto de sistemas RAG.

Para una guía completa de fine-tuning, consulta recursos especializados en el tema.

---

## 🎯 ¿Cuándo Considerar Fine-tuning en RAG?

### Escenarios Donde Fine-tuning Puede Ayudar

#### 1. **Fine-tuning del Modelo de Embeddings**

**Cuándo**:
- Tu dominio es muy específico (médico, legal, técnico)
- Los embeddings generales no capturan bien la semántica de tu dominio
- Tienes datos etiquetados (pares query-documento relevante)

**Ejemplo**:
```python
# Dominio médico: términos técnicos
# Embedding genérico puede confundir:
"ACE inhibitor" vs "ACE2 receptor"

# Embedding fine-tuneado en dominio médico:
# Entiende la diferencia específica
```

**Recursos**:
- Sentence Transformers training: https://www.sbert.net/docs/training/overview.html
- OpenAI embeddings fine-tuning: https://platform.openai.com/docs/guides/embeddings

#### 2. **Fine-tuning del LLM para Generación**

**Cuándo**:
- Necesitas un tono/estilo muy específico
- Formato de respuesta muy estructurado
- Dominio ultra-especializado con vocabulario único

**Ejemplo**:
```python
# Fine-tune para respuestas en formato específico
Input: "¿Cuál es el diagnóstico?"
Output: """
Diagnóstico: [nombre]
Código ICD-10: [código]
Severidad: [1-5]
Tratamiento recomendado: [lista]
"""
```

**Recursos**:
- OpenAI fine-tuning: https://platform.openai.com/docs/guides/fine-tuning
- Hugging Face fine-tuning: https://huggingface.co/docs/transformers/training

---

## 🆚 RAG vs Fine-tuning vs RAG + Fine-tuning

### Comparación Rápida

| Aspecto | Solo RAG | Solo Fine-tuning | RAG + Fine-tuning |
|---------|----------|------------------|-------------------|
| **Costo** | $ | $$$ | $$$$ |
| **Tiempo** | Días | Semanas | Semanas |
| **Actualización** | Inmediata | Requiere re-train | Inmediata (RAG) |
| **Precisión factual** | ⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Personalización** | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |

### Matriz de Decisión

```
¿Necesitas información actualizada frecuentemente?
├─ SÍ → RAG (posiblemente + fine-tuning para tono)
└─ NO
   └─ ¿Necesitas cambiar comportamiento/estilo del modelo?
      ├─ SÍ → Fine-tuning (posiblemente + RAG para hechos)
      └─ NO → RAG es suficiente
```

---

## 💡 Casos de Uso: RAG + Fine-tuning

### Ejemplo 1: Asistente Legal

**Problema**: Necesitas precisión factual + tono legal formal

**Solución**:
- **RAG**: Para recuperar casos, leyes, precedentes actualizados
- **Fine-tuning**: Para generar respuestas en lenguaje legal apropiado

```python
# Pipeline híbrido
def legal_assistant(query):
    # 1. RAG: recuperar casos relevantes
    relevant_cases = rag_retrieval(query)

    # 2. Fine-tuned LLM: generar respuesta en tono legal
    response = legal_llm.generate(
        query,
        context=relevant_cases,
        # Modelo fine-tuneado en documentos legales
    )

    return response
```

### Ejemplo 2: Soporte Técnico de Producto

**Problema**: Documentación actualizada + respuestas en estilo de la marca

**Solución**:
- **RAG**: Para docs actualizadas de productos
- **Fine-tuning**: Para mantener tono de la marca

---

## 📚 Recursos para Aprender Fine-tuning

### Papers Fundamentales

1. **"Fine-Tuning Language Models from Human Preferences"**
   - https://arxiv.org/abs/1909.08593
   - Técnicas de fine-tuning con RLHF

2. **"LoRA: Low-Rank Adaptation of Large Language Models"**
   - https://arxiv.org/abs/2106.09685
   - Fine-tuning eficiente

3. **"Parameter-Efficient Fine-Tuning (PEFT)"**
   - Técnicas para fine-tuning con menos recursos

### Herramientas

1. **Hugging Face Transformers**
   - https://huggingface.co/docs/transformers/training
   - Fine-tuning de modelos open source

2. **OpenAI Fine-tuning API**
   - https://platform.openai.com/docs/guides/fine-tuning
   - Fine-tuning de GPT-3.5/GPT-4

3. **Axolotl**
   - https://github.com/OpenAccess-AI-Collective/axolotl
   - Framework para fine-tuning de LLMs

4. **LLaMA Factory**
   - https://github.com/hiyouga/LLaMA-Factory
   - Fine-tuning eficiente con LoRA/QLoRA

### Cursos

1. **DeepLearning.AI - Finetuning Large Language Models**
   - https://www.deeplearning.ai/short-courses/finetuning-large-language-models/

2. **Hugging Face Course - Fine-tuning**
   - https://huggingface.co/learn/nlp-course/chapter3/1

---

## ⚠️ Advertencias Importantes

### 1. **Fine-tuning No Reemplaza RAG para Hechos**

```python
# ❌ Mal enfoque
# Fine-tunear modelo con todos los documentos
# Problema: Información queda "congelada" en el modelo

# ✅ Buen enfoque
# RAG para información factual + Fine-tuning para estilo/formato
```

### 2. **Costo vs Beneficio**

**Costo de fine-tuning**:
- Datos de entrenamiento: $$
- Compute para training: $$$
- Tiempo de ingeniería: $$$$
- Mantenimiento y actualizaciones: $$

**Pregunta clave**: ¿RAG solo puede lograr 90% del resultado por 10% del costo?

### 3. **Overfitting**

El modelo fine-tuneado puede perder capacidades generales:

```python
# Antes del fine-tuning
model("What is Python?") → "Python is a programming language..."

# Después de fine-tuning agresivo en dominio médico
model("What is Python?") → "Python is a species of snake... [respuesta médica]"
```

---

## 🎯 Checklist: ¿Necesito Fine-tuning?

Considera fine-tuning si **todas** estas condiciones se cumplen:

- [ ] RAG solo no es suficiente (has probado y optimizado)
- [ ] Tienes datos de calidad para entrenar (>1000 ejemplos)
- [ ] El beneficio justifica el costo (ROI claro)
- [ ] Tienes recursos técnicos para mantener el modelo
- [ ] El dominio es lo suficientemente específico

Si NO cumples todas, **RAG solo** probablemente es mejor opción.

---

## 🔄 Iteración Recomendada

```
1. Empieza con RAG básico
   ↓
2. Optimiza RAG (chunking, retrieval, prompting)
   ↓
3. Si aún no es suficiente, evalúa fine-tuning
   ↓
4. Empieza con fine-tuning de embeddings (menos costoso)
   ↓
5. Si es necesario, fine-tuning del LLM
   ↓
6. Combina RAG + Fine-tuning
```

---

## 📖 Conclusión

**Fine-tuning es una herramienta poderosa, pero NO es el primer recurso.**

Para la mayoría de aplicaciones RAG:
- ✅ Empieza con RAG solo
- ✅ Optimiza RAG exhaustivamente
- ✅ Considera fine-tuning solo si hay un gap claro

**Regla de oro**: Si puedes lograr tu objetivo con RAG, hazlo. Fine-tuning añade complejidad, costo y mantenimiento significativos.

---

## 📚 Recursos Adicionales

- **Embeddings fine-tuning**: [modulos/08-fine-tuning/embeddings-finetuning.md](./embeddings-finetuning.md)
- **LLM fine-tuning**: [modulos/08-fine-tuning/llm-finetuning.md](./llm-finetuning.md)
- **Papers**: [recursos/papers.md](../../recursos/papers.md)

---

**[← Módulo 7: Optimización](../07-optimizacion/)** | **[Volver al Roadmap →](../../README.md)**
