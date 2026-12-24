# ADR 0002 · GitHub Actions como herramienta de CI en el curso

- **Estado:** aceptada
- **Contexto:** el código vive en GitHub y los estudiantes trabajan sobre forks. Las guías de evaluación también mencionan Jenkins y GitLab CI.
- **Decisión:** usar GitHub Actions en los laboratorios por estar integrado al repositorio y no requerir infraestructura propia. Se mantiene un `Jenkinsfile` equivalente como referencia.
- **Consecuencias:** cero instalación para los estudiantes. Los conceptos (evento, etapas, pasos, artefactos) se transfieren a Jenkins o GitLab CI.
