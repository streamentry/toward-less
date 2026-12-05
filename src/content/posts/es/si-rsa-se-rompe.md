---
title: "Si RSA cae, ¿quién podrá leer los secretos del pasado?"
description: "Una ruptura criptográfica solo expone los datos que permiten recuperar los protocolos y registros conservados."
lang: es
slug: si-rsa-se-rompe
translationKey: when-rsa-breaks-2026
pubDatetime: 2026-12-02T09:04:00+07:00
draft: false
featured: false
tags: [technology]
---

Un cable diplomático interceptado hoy puede perder su valor mañana o influir en una negociación dentro de diez años. Si fuera posible romper RSA en la práctica, ¿podría leerse? **Depende de cómo se establecieron las claves de cifrado.**

## No existe una llave universal

Las conexiones TLS antiguas que transportaban claves con RSA y los correos cifrados con RSA podrían quedar expuestos si se conservaron los registros necesarios. TLS 1.3 eliminó ese transporte: romper únicamente la firma RSA no recupera claves de sesiones anteriores establecidas mediante Diffie–Hellman efímero de curva elíptica (ECDHE), aunque sí amenaza la autenticación y las firmas digitales.

Un ordenador cuántico suficientemente potente que ejecute el algoritmo de Shor amenazaría tanto RSA como la criptografía convencional de curva elíptica. AES-256 con claves protegidas independientemente no cae por ese mismo mecanismo. Sin embargo, usar AES-256 no garantiza la seguridad de todo el sistema: importa cómo se establecen las claves.

## El valor del silencio

Un Estado que lograra ese avance en secreto podría obtener una ventaja de inteligencia. Revelarlo alentaría a sus rivales a migrar; mantenerlo oculto podría ser racional. Es una hipótesis sobre incentivos, no evidencia de que algún país lo haya logrado.

NIST denomina al riesgo retrospectivo «recopilar ahora, descifrar después». Sus estándares de 2024 incluyen ML-KEM para establecer claves, y ML-DSA y SLH-DSA para firmas. Están diseñados para resistir ataques cuánticos, no garantizados contra cualquier descubrimiento futuro.

La cuestión práctica es cuánto tiempo debe permanecer secreta la información y cuánto llevará sustituir la criptografía vulnerable. Conviene inventariar las dependencias y priorizar los secretos de larga duración.

---

- [Eric Rescorla, RFC 8446: TLS 1.3 (August 2018), §1.2 and Appendix E.8](https://www.rfc-editor.org/rfc/rfc8446.html)
- [NIST, What Is Post-Quantum Cryptography?](https://www.nist.gov/cybersecurity-and-privacy/what-post-quantum-cryptography)
- [NIST, First three finalized post-quantum standards (13 August 2024)](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards)
