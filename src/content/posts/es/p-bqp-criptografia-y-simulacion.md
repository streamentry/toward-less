---
title: "Si P = BQP, ¿qué se rompe realmente?"
description: "Un rumor matemático, una alerta de seguridad real y una inferencia injustificada sobre la simulación."
lang: es
slug: p-bqp-criptografia-y-simulacion
translationKey: p-bqp-cryptography-simulation-2026
pubDatetime: 2026-12-05T07:20:00+07:00
draft: false
featured: false
tags: [technology]
---

El 4 de diciembre de 2026, Elon Musk sugirió que los ordenadores cuánticos no superarían a los clásicos si viviéramos en una simulación. Respondía a una discusión sobre el rumor no confirmado de que el MIT había demostrado P = BQP. No fue posible acceder a la publicación original de X durante la comprobación, pero su respuesta apareció en un espejo público.

## Lo confirmado

El 2 de diciembre, ONCD, NSA y CISA anunciaron que empresas de IA avanzada habían comunicado hallazgos que afectan a parte de la criptografía actual. Según su evaluación, aún no suponían una amenaza inmediata y generalizada. La NSA pidió también acelerar la migración de los sistemas de seguridad nacional a la criptografía poscuántica. Ningún comunicado confirma una prueba de P = BQP ni la ruptura de RSA o ECC. A fecha de 5 de diciembre, no se encontró una demostración pública de la igualdad.

## Qué significaría

P contiene problemas de decisión resolubles en tiempo polinómico clásico determinista; BQP permite computación cuántica con error acotado. Si P = BQP, existirían algoritmos clásicos polinómicos para la factorización y los logaritmos discretos a través de versiones de decisión de los problemas estudiados por Shor en 1995. Fallarían asintóticamente los supuestos de dificultad de RSA, la criptografía de curva elíptica y Diffie–Hellman convencional. Pero tiempo polinómico no significa tiempo práctico: n^100 pasos podrían resultar inútiles con claves reales.

La igualdad no implica P = NP, no rompe automáticamente AES ni los esquemas poscuánticos basados en retículos, ni demuestra que todas las tareas de muestreo cuántico se puedan simular clásicamente de forma eficiente. Debilitaría un argumento central sobre las ventajas cuánticas en problemas de decisión, no todos los usos del hardware.

## Una simulación no es una explicación

Un ordenador clásico externo podría simular un universo cuántico a un coste enorme. Los ordenadores cuánticos internos aún podrían superar a los clásicos internos. El simulador externo también podría ser cuántico o regirse por otra física. La intuición de Musk exige hipótesis adicionales sobre sus recursos y su relación con nuestra computación.

Ni P = BQP ni su negación resuelven si vivimos en una simulación.

## Consecuencias prácticas

La IA podría descubrir un algoritmo clásico de criptoanálisis más rápido sin resolver estas cuestiones ni esperar un gran ordenador cuántico. Eso hace más urgente migrar, no entrar en pánico. Inventariar dependencias, proteger secretos duraderos y planificar actualizaciones con estándares evaluados como ML-KEM, ML-DSA y SLH-DSA de NIST es prudente. No garantizan protección frente a descubrimientos futuros. Actuemos ante la alerta confirmada y suspendamos el juicio sobre el rumor.

---

- [Elon Musk (@elonmusk), X reply on simulation and quantum computing, 4 December 2026, status 2128761109532287270](https://x.com/elonmusk/status/2128761109532287270) ([mirror](https://nitter.cf/elonmusk/with_replies)).
- [PQprobe, AI Cryptography Rumors: The Response Is Rotation Either Way, 28 November 2026](https://pqprobe.com/blog/ai-cryptography-rumors-rotation).
- [ONCD, NSA and CISA, Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities, 2 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/).
- [NSA, Immediate Transition to Post-Quantum Cryptography, 2 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/).
- [Peter W. Shor, Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer, 1995](https://arxiv.org/abs/quant-ph/9508027).
- [NIST, Approval of Three Post-Quantum Cryptography Standards, 13 August 2024](https://csrc.nist.gov/news/2024/postquantum-cryptography-fips-approved).
