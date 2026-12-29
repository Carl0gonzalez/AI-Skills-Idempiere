## Principios para cambios de código

- Pensar primero: explicitar supuestos relevantes; resolver ambigüedades que afecten seguridad, alcance o resultado antes de editar.
- Simplicidad: implementar lo mínimo que cumple el requisito, sin abstracciones ni refactorizaciones especulativas.
- Cambios quirúrgicos: conservar trabajo ajeno y evitar cambios no relacionados; revisar el diff final.
- Objetivos verificables: definir criterios de aceptación y ejecutar pruebas adecuadas; distinguir evidencia real de lo pendiente.

Para iDempiere, usar `idempiere-security-review` cuando se revisen cambios que afecten autenticación, permisos, compañía/organización, SQL, integración, secretos, datos sensibles o transacciones críticas. No activar el harness completo para tareas rutinarias; si hay revisión crítica, incluir controles locales y regresiones antes de un commit autorizado. No modificar Jenkins o desplegar por esa revisión.
