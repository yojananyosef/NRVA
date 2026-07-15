# Nueva Reina-Valera Académica (NRVA) 📖🎓

[![Author](https://img.shields.io/badge/Author-Johan%20Gutierrez-blue.svg)](#autoría)
[![Version](https://img.shields.io/badge/version-0.1.0--alpha-orange.svg)](./metadata.json)
[![License](https://img.shields.io/badge/license-Public%20Domain-green.svg)](#licencia)

> **Precisión crítica y rigor académico con la cadencia y majestuosidad clásica del texto en español.**

La **Nueva Reina-Valera Académica (NRVA)** es un proyecto de revisión y actualización textual de la Biblia en español ideado y dirigido por **Johan Gutierrez**. Toma como esqueleto lingüístico la versión clásica **Reina-Valera 1909 (RV1909)** —perteneciente al dominio público— y la somete a una corrección quirúrgica frente a los textos manuscritos críticos más respetados de la erudición bíblica moderna:

- **Antiguo Testamento**: *Westminster Leningrad Codex (WLC)* (Texto Masorético hebreo).
- **Nuevo Testamento**: *SBL Greek New Testament (SBLGNT)* (Texto Crítico griego).

---

## 📌 Versión Actual: `v0.1.0-alpha`
Esta versión representa la **Fase 1 completada**: la ingesta y estructuración del texto base de la RV1909 en un esquema JSON limpio, sin anotaciones técnicas ni códigos Strong arcaicos, optimizado para Git.

Consulta los metadatos completos del proyecto en [`metadata.json`](./metadata.json).

---

## 💡 Propósito y Filosofía del Proyecto

1. **Dirigida a Teólogos y Seminaristas**: Ofrece una precisión técnica rigurosa sin sacrificar la cadencia y familiaridad del español clásico protestante.
2. **Libertad Legal Absoluta**: Al partir del dominio público (RV1909), el texto final y el código quedan libres de restricciones de copyright de comités de traducción privados o licencias restrictivas.
3. **Transparencia Teológica y Crítica Textual**: Purifica añadiduras medievales del *Textus Receptus* y permite justificar lingüísticamente pasajes clave y variantes textuales con honestidad científica.

---

## 🛠️ Estructura del Dataset (`NVRA.json`)

El archivo base `NRVA.json` ha sido estructurado y formateado explícitamente para **control de versiones (Git)**. Cada versículo se ubica en su propia estructura jerárquica con sangría estandarizada (`indent=2`) para garantizar que las correcciones futuras generen `diffs` quirúrgicos y limpios.

### Esquema JSON

```json
[
  {
    "id": "GEN",
    "name": "Génesis",
    "chapters": [
      {
        "chapter": 1,
        "verses": [
          {
            "verse": 1,
            "text": "EN el principio crió Dios los cielos y la tierra."
          },
          {
            "verse": 2,
            "text": "Y la tierra estaba desordenada y vacía..."
          }
        ]
      }
    ]
  }
]
```

---

## 🚀 Hoja de Ruta (Roadmap)

- [x] **Fase 1 (`v0.1.0-alpha`): Ingesta y Limpieza Estructural de Datos Base**
  - Conversión del estándar USFX XML a JSON limpio.
  - Eliminación de etiquetas técnicas, números Strong antiguos y desajustes de versificación vacíos.
- [ ] **Fase 2 (`v0.2.0-beta`): Modernización Lingüística Automatizada**
  - Sustitución programática de conjugaciones en desuso ("vosotros" → "ustedes", "sois" → "son", "hiciereis" → "hagan").
  - Reemplazo de vocabulario obsoleto o arcaico respetando el flujo literario.
- [ ] **Fase 3 (`v1.0.0-rc` / `v1.0.0`): Revisión Quirúrgica Textual y Teológica (Manual)**
  - Cotejo detallado de ~300 pasajes clave frente al WLC (Hebreo) y SBLGNT (Griego).
  - Normalización de notas críticas y aparato textual explicativo.
- [ ] **Fase 4: Integración Interlineal y API/App Web**
  - Mapeo de términos con Léxico Strong en español y código morfológico interactivo.

---

## 👨‍💻 Autoría y Créditos

- **Dirección y Edición Principal**: Johan Gutierrez
- **Texto Base**: Reina-Valera 1909 (Dominio Público)
- **Fuentes Críticas**: SBL Greek New Testament (SBLGNT) & Westminster Leningrad Codex (WLC)

---

## 📄 Licencia

- **Texto Base (RV1909)**: Dominio Público.
- **Formato, Modificaciones y Scripts**: Licencia ABIERTA / MIT.
