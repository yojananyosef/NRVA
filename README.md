# Nueva Reina-Valera Académica (NRVA) 📖🎓

[![Author](https://img.shields.io/badge/Author-Johan%20Guti%C3%A9rrez-blue.svg)](#autor%C3%ADa-y-cr%C3%A9ditos)
[![Version](https://img.shields.io/badge/version-0.2.0--beta-orange.svg)](./metadata.json)
[![License](https://img.shields.io/badge/license-Public%20Domain-green.svg)](#licencia)

> **Precisión crítica y rigor académico con la cadencia y majestuosidad clásica del texto en español.**

La **Nueva Reina-Valera Académica (NRVA)** es un proyecto de revisión y actualización textual de la Biblia en español ideado y dirigido por **Johan Gutiérrez**. Toma como esqueleto lingüístico la versión clásica **Reina-Valera 1909 (RV1909)** —perteneciente al dominio público— y la somete a una corrección quirúrgica frente a los textos manuscritos críticos más respetados de la erudición bíblica moderna:

- **Antiguo Testamento**: *Westminster Leningrad Codex (WLC)* (Texto Masorético hebreo).
- **Nuevo Testamento**: *SBL Greek New Testament (SBLGNT)* (Texto Crítico griego).

---

## 📌 Versión Actual: `v0.2.0-beta`
Esta versión representa la **Fase 2 completada (Modernización Lingüística Automatizada)**:
- **17,362 versículos actualizados** (55.86% del texto total) mediante sustitución programática con límites de palabra (`regex \b`).
- Adaptación ortográfica según la **normativa RAE 2010** (descontinuación de tildes obsoletas en monosílabos como `fue`, `dio`, `vio`, `creó`, `fio` y preposiciones `a`, `e`).
- Transición pronominal masiva (`vosotros` → `ustedes`, `vuestro` → `su/sus`).
- Corrección léxica de falsos amigos (`crió` → `creó`, `haz` → `faz`, `mas` → `pero`, `empero` → `sin embargo`).

Consulta los metadatos completos y métricas del proyecto en [`metadata.json`](./metadata.json).

---

## 💡 Propósito y Filosofía del Proyecto

1. **Dirigida a Teólogos y Seminaristas**: Ofrece una precisión técnica rigurosa sin sacrificar la cadencia y familiaridad del español clásico protestante.
2. **Libertad Legal Absoluta**: Al partir del dominio público (RV1909), el texto final y el código quedan libres de restricciones de copyright de comités de traducción privados o licencias restrictivas.
3. **Transparencia Teológica y Crítica Textual**: Purifica añadiduras medievales del *Textus Receptus* y permite justificar lingüísticamente pasajes clave y variantes textuales con honestidad científica.

---

## 🛠️ Estructura del Dataset y Distribución

El proyecto ofrece **dos formatos de distribución** para optimizar tanto la colaboración en Git como el consumo liviano en aplicaciones web/móviles:

1. **`NRVA.json` (Corpus Monolítico)**: Dataset completo formateado con sangría estandarizada (`indent=2`) ideal para control de versiones en Git y análisis globales.
2. **`books/*.json` (66 Libros Individuales)**: Directorio con 66 archivos independientes (`books/GEN.json`, `books/2JN.json`, etc.) diseñados para cargas estáticas livianas en clientes web/móviles sin transferir el corpus completo.

### Esquema JSON (con Soporte Opcional para Notas)

Cada versículo contiene su número y texto. El campo `"notas"` es **opcional** y solo se incluye cuando el versículo posee anotaciones del aparato crítico (WLC / SBLGNT) o notas teológicas, manteniendo el tamaño de los archivos al mínimo:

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
            "text": "EN el principio creó Dios los cielos y la tierra."
          },
          {
            "verse": 2,
            "text": "Y la tierra estaba desordenada y vacía, y las tinieblas estaban sobre la faz del abismo..."
          }
        ]
      }
    ]
  }
]
```

### 🔄 Herramienta de Sincronización (`scripts/sync_books.py`)

Para garantizar que ambas distribuciones permanezcan siempre perfectamente sincronizadas:

```bash
# Dividir NRVA.json en los 66 archivos de books/ y asegurar el campo 'notas'
python3 scripts/sync_books.py split

# Reconstruir NRVA.json a partir de las modificaciones en books/
python3 scripts/sync_books.py merge

# Validar integridad estructural y recuento de 31,084 versículos
python3 scripts/sync_books.py validate
```

---

## 🚀 Hoja de Ruta (Roadmap)

- [x] **Fase 1 (`v0.1.0-alpha`): Ingesta y Limpieza Estructural de Datos Base**
  - Conversión del estándar USFX XML a JSON limpio.
  - Eliminación de etiquetas técnicas, números Strong antiguos y desajustes de versificación vacíos.
- [x] **Fase 2 (`v0.2.0-beta`): Modernización Lingüística Automatizada**
  - Sustitución programática de conjugaciones en desuso ("vosotros" → "ustedes", "vuestro" → "su/sus").
  - Adaptación a la normativa ortográfica RAE 2010 y reemplazo de vocabulario obsoleto respetando el flujo literario.
  - Generación de scripts de auditoría e historial de cambios (`log_modernization.json`).
- [ ] **Fase 3 (`v1.0.0-rc` / `v1.0.0`): Revisión Quirúrgica Textual y Teológica (Manual)**
  - Cotejo detallado de ~300 pasajes clave frente al WLC (Hebreo) y SBLGNT (Griego).
  - Normalización de notas críticas y aparato textual explicativo.
- [ ] **Fase 4: Integración Interlineal y API/App Web**
  - Mapeo de términos con Léxico Strong en español y código morfológico interactivo.

---

## 👨‍💻 Autoría y Créditos

- **Dirección y Edición Principal**: Johan Gutiérrez
- **Texto Base**: Reina-Valera 1909 (Dominio Público)
- **Fuentes Críticas**: SBL Greek New Testament (SBLGNT) & Westminster Leningrad Codex (WLC)

---

## 📄 Licencia

- **Texto Base (RV1909)**: Dominio Público.
- **Formato y Modificaciones**: Licencia ABIERTA / MIT.
