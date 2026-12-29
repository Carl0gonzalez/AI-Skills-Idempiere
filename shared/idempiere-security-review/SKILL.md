---
name: idempiere-security-review
description: >-
  Audita seguridad de cambios o plugins iDempiere y revisa riesgos críticos antes de un commit: aislamiento de compañía/organización, roles, SQL, REST, transacciones, credenciales y 2Packs. Usar para revisiones de seguridad, incidentes y cambios que afecten límites de confianza o datos sensibles; no activar el harness completo en tareas rutinarias.
---

# Revisión de seguridad iDempiere

Confirma el repositorio, revisión, release, alcance, diferencias locales y entorno de pruebas. No ejecutes contra producción, no pruebes credenciales reales, no publiques hallazgos ni reescribas historial sin autorización específica. Conservar cambios ajenos.

## Antes de implementar cambios críticos

- Identifica entradas no confiables, activos/datos afectados, actores, roles y frontera de compañía/organización; describe qué pasa ante fallo, reintento y concurrencia. Resuelve las ambigüedades que cambian el diseño antes de editar.
- Define un caso positivo y controles negativos reproducibles. Verifica APIs y controles de acceso en la versión real, no supongas que la interfaz o el contexto de sesión filtran todas las consultas.
- Mantén los cambios acotados. Usa las skills de arquitectura, REST, pruebas y 2Pack aplicables; no sustituyas el control de seguridad por una compilación exitosa.

## Revisión

Lee [la matriz de revisión](references/checklist.md) según superficies del cambio, siguiendo entradas hasta datos, efectos y salida. Distingue vulnerabilidad comprobada, riesgo condicionado y falso positivo. No imprimas secretos ni datos personales.

Ejecuta el control local con `python3 scripts/local_review.py /ruta/raiz-git` (ruta del script respecto a esta skill). Para una auditoría histórica autorizada agrega `--history`; el análisis del directorio y Semgrep sigue incluido. La revisión usa reglas locales, sin enviar código, sin Jenkins ni hooks. Consulta [herramientas locales y auditoría profunda](references/local-tools.md). Si falta una herramienta, hay errores o se excluyen archivos relevantes, deja la verificación incompleta; no declares seguridad demostrada. No toda alerta de Semgrep confirma una vulnerabilidad.

## Cierre

Para cada hallazgo: gravedad, archivo/línea, condición de explotación, impacto, evidencia redactada y remediación mínima. Prueba el caso positivo y los negativos aplicables contra una base/fixture aislada. Compara el diff final y comunica pruebas ejecutadas, fallidas y pendientes. Antes de un commit autorizado de cambios críticos, resuelve o documenta con el usuario riesgos relevantes, errores de herramientas y pruebas pendientes; no hagas commit automático.
