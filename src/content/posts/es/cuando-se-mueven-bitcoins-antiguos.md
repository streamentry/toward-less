---
title: "Cuando se mueven 800 bitcoins antiguos, ¿qué sabemos realmente?"
description: "Una alerta criptográfica de IA, bitcoins inactivos y la diferencia entre firma válida y propiedad legítima."
lang: es
slug: cuando-se-mueven-bitcoins-antiguos
translationKey: old-bitcoin-moves-2026
pubDatetime: 2026-12-04T08:00:00+07:00
draft: false
featured: false
tags: [technology]
---

Según una captura de una publicación del 3 de diciembre de 2026 de [Galaxy Research (@glxyresearch)][g], dieciséis recompensas mineras de 50 BTC de diciembre de 2009 y enero de 2010 se movieron por primera vez: 800 BTC, unos 47 millones de dólares al precio indicado. Llevaban casi diecisiete años inactivas. Las cifras proceden de la captura; el hilo original no fue accesible y las transacciones no se reconstruyeron de forma independiente. [Crypto.news][c] y [Decrypt][d] también informaron de los movimientos citando el análisis de Galaxy.

## Una alerta real, una ruptura sin demostrar

El 2 de diciembre, [ONCD, NSA y CISA][n] confirmaron hallazgos asistidos por IA que afectan a la criptografía existente, pero consideraron que no suponían una amenaza inmediata y generalizada. [Ocho empresas tecnológicas][o] apoyaron acelerar la transición a estándares poscuánticos.

Ese día, el criptógrafo [Filippo Valsorda][v] apuntó a una posible debilidad en curvas elípticas de 256 bits. Es una interpretación, no un ataque divulgado. El [RFC 9151 de abril de 2022][r] muestra que ya se preferían ciertos parámetros más fuertes.

## Por qué está en juego la propiedad

Bitcoin usa secp256k1 tanto en [ECDSA como en las firmas Schnorr][b]. Si fuera viable recuperar claves privadas en esa curva, las claves públicas expuestas serían un riesgo. Ethereum comparte el riesgo de las firmas de cuenta; si otras curvas relacionadas resultaran afectadas, también podrían peligrar las firmas de validadores y ciertas pruebas. La minería y los límites de emisión no se romperían automáticamente.

El [BIP 360 de Bitcoin][p] sigue siendo un borrador, no una protección poscuántica completa. El 23 de noviembre, [Kev Wedderburn de la Ethereum Foundation][e] describió planes de firmas y compromisos basados en funciones hash.

## Lo que el movimiento no revela

Un propietario podría estar cambiando de custodia por la alerta. Hay otro motivo posible: en mayo, [Alex Thorn de Galaxy][t] documentó una demanda en Nueva York que reclamaba 39.069 direcciones inactivas. No se ha verificado aquí si incluía estas dieciséis recompensas. Ambos medios indican que las dieciséis direcciones de origen figuraban en la demanda. El historial minero compartido y los envíos a nuevas direcciones P2WSH son compatibles con una migración coordinada de custodia, pero no la demuestran.

Una transacción válida no revela si quien firma es el dueño original, un ladrón o un gobierno. Es concebible una capacidad estatal secreta; aquí no hay pruebas de participación estatal.

Demostraciones independientes de recuperación de claves o gastos no autorizados confirmados de propietarios sin relación cambiarían la evaluación. Mientras tanto, tomemos en serio la alerta sin confundir una coincidencia con una prueba. La migración debe preceder a una ruptura práctica: después, una misma firma podría representar al propietario o al atacante.

---

- [Galaxy Research (@glxyresearch), “In the early hours of Dec. 3,” December 3, 2026 (X status 2128485074375238082)][g]
- [ONCD, NSA and CISA, Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities, December 2, 2026][n]
- [OpenAI et al., Joint Statement on Transition to Post-Quantum Cryptography, December 2, 2026][o]
- [Filippo Valsorda, What to Make of the NSA Advisory, December 2, 2026][v]
- [D. Cooley, RFC 9151, April 2022][r]
- [Pieter Wuille, Jonas Nick and Tim Ruffing, BIP 340: Schnorr Signatures for secp256k1, January 19, 2020][b]
- [Hunter Beast, Ethan Heilman and Isabel Foxen Duke, BIP 360: Pay-to-Merkle-Root (P2MR), draft assigned December 18, 2024][p]
- [Kev Wedderburn, PQAI #0: Preparing Ethereum for a Post-Quantum, Post-AI World, November 23, 2026][e]
- [Alex Thorn, ‘Salomon Brothers’ Client Sues to Claim Legal Ownership of Satoshi’s Coins, May 27, 2026][t]
- [Lawrence Mondal, Bitcoin dormancy record falls as $47M in BTC moves after nearly 17 years, Crypto.news, December 3, 2026][c]
- [Jose Antonio Lanz, Satoshi-Era Bitcoin Stirs: Oldest-Ever Dormant Coins Move as Market Panics, Decrypt, December 3, 2026][d]


[g]: https://x.com/glxyresearch/status/2128485074375238082
[n]: https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/
[o]: https://openai.com/index/joint-statement-post-quantum-cryptography/
[v]: https://words.filippo.io/nsa-advisory/
[r]: https://www.rfc-editor.org/rfc/rfc9151.html
[b]: https://bips.dev/340/
[p]: https://bips.dev/360/
[e]: https://blog.ethereum.org/en/2026/11/23/pqai-0
[t]: https://www.galaxy.com/insights/research/satoshi-bitcoin-salomon-brothers-patoshi-abandoned-property-new-york-noah-doe-lawsuit

[c]: https://crypto.news/bitcoin-dormancy-record-800-btc/
[d]: https://decrypt.co/384507/satoshi-era-bitcoin-stirs-oldest-ever-dormant-coins-move
