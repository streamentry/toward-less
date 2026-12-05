---
title: "Por qué Google abandona P-256 pero conserva P-384"
description: "Una política de seguridad concreta aporta más evidencia que un rumor sobre el fin de la criptografía de curva elíptica."
lang: es
slug: por-que-google-deja-p256
translationKey: google-p256-p384-2026
pubDatetime: 2026-12-05T00:00:00+07:00
draft: false
featured: false
tags: [technology]
---

El 4 de diciembre de 2026, Martin Shkreli difundió afirmaciones de su Godel Terminal: una ruptura práctica de P-256 y el pronóstico, atribuido a un director tecnológico anónimo, de que pronto sería fácil atacar las curvas elípticas. [OfficeChai informó sobre P-256 y P = BQP el 5 de diciembre][rumor]. El pronóstico aparece en una captura de su publicación; no se pudo verificar independientemente el mensaje original ni su fuente. El [comunicado anterior del gobierno estadounidense][nsa] confirma descubrimientos que afectan a la criptografía vigente, no el ataque ni la demostración matemática rumoreados.

## Qué cambia Google realmente

El 3 de diciembre, el [equipo de seguridad de Chrome][chrome] anunció que pretende dejar de confiar en claves de autoridades de certificación (CA) que utilicen P-256 el 15 de marzo de 2027. Es un plazo normativo, no una fecha prevista de ataque. [Google Trust Services][gts] planea suspender la emisión ECDSA hasta desplegar claves intermedias P-384 o superiores; no anunció cambios inmediatos en la emisión RSA.

P-384 también es una curva elíptica. Según las [estimaciones de NIST][nist] bajo ataques clásicos convencionales, P-256 ofrece 128 bits de seguridad y P-384, 192. La diferencia de trabajo estimado es de aproximadamente 2^64 veces. Un algoritmo nuevo podría alterar totalmente esa relación. Conservar temporalmente la curva mayor es compatible con la preocupación por las menores; no demuestra que todas estas estén comprometidas ni que las mayores sean seguras indefinidamente.

## ¿Qué cambiaría el diagnóstico?

Una demostración de P = BQP implicaría, a partir del [resultado de Shor][shor], algoritmos clásicos de tiempo polinómico para la factorización y los logaritmos discretos, entre otros problemas. Tiempo polinómico no significa velocidad útil. No se encontró una demostración pública.

[Bitcoin][btc] y las [transacciones ordinarias de Ethereum][eth] usan secp256k1, no P-256. Un ataque específico a P-256 podría no afectarlos. Uno general contra logaritmos discretos en curvas de tamaño similar podría amenazar la propiedad, especialmente si las claves públicas están expuestas. Las CA pueden cambiar de tipo de clave; la migración de una cadena de bloques requiere además consenso, soporte de las carteras y acción de los titulares actuales.

La evidencia que más falta hace es una caracterización fiable de las curvas afectadas y del coste computacional. Mientras tanto, aceleremos la migración criptográfica evaluada sin confundir un plazo, una fuente anónima o una política con un ataque demostrado.

---

- [Chrome Security Team, Keeping HTTPS Connections Safe in Chrome, 3 December 2026][chrome]
- [Google Trust Services, December 2026 – Issuing CA Defaults and Cryptographic Updates, 3 December 2026][gts]
- [ONCD, NSA and CISA, Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities, 2 December 2026][nsa]
- [OfficeChai Team, Martin Shkreli Claims OpenAI Has Disclosed A P=BQP Result To US Intelligence, Says P-256 Curve Has A “Practical Break”, 5 December 2026][rumor]
- [Elaine Barker, NIST SP 800-57 Part 1 Rev. 5, Recommendation for Key Management, May 2020][nist]
- [Peter W. Shor, Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer, 1995][shor]
- [Pieter Wuille, Jonas Nick and Tim Ruffing, BIP 340: Schnorr Signatures for secp256k1, 19 January 2020][btc]
- [Ethereum documentation, Transactions][eth]

[chrome]: https://blog.google/security/keeping-https-connections-safe-in-chrome/
[gts]: https://developers.google.com/public-key-infrastructure/updates/december2026-issuing-ca-defaults
[nsa]: https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/
[rumor]: https://officechai.com/ai/martin-shkreli-claims-openai-has-disclosed-a-pbqp-result-to-us-intelligence-says-p-256-curve-has-a-practical-break/
[nist]: https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final
[shor]: https://arxiv.org/abs/quant-ph/9508027
[btc]: https://github.com/bitcoin/bips/blob/master/bip-0340.mediawiki
[eth]: https://ethereum.org/developers/docs/transactions/
