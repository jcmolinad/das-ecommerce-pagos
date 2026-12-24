# ADR 0001 · Arquitectura hexagonal para el servicio de pagos

- **Estado:** aceptada
- **Contexto:** el servicio depende de una pasarela de pago externa y de un almacenamiento. Queremos probar cada cambio en el pipeline de CI sin credenciales ni servicios externos, y poder cambiar de pasarela sin tocar las reglas de negocio.
- **Decisión:** separar dominio, casos de uso y adaptadores, con puertos (`PasarelaDePago`, `RepositorioDePagos`) que el dominio define y los adaptadores implementan.
- **Consecuencias:** las pruebas reemplazan los adaptadores por dobles de prueba y corren en segundos. A cambio, hay más archivos y una capa de indirección que el equipo debe entender.
