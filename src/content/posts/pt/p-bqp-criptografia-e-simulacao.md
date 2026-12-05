---
title: "Se P = BQP, o que realmente se quebra?"
description: "Um rumor matemático, um alerta real e uma inferência injustificada sobre a simulação."
lang: pt
slug: p-bqp-criptografia-e-simulacao
translationKey: p-bqp-cryptography-simulation-2026
pubDatetime: 2026-12-05T07:20:00+07:00
draft: false
featured: false
tags: [technology]
---

Em 4 de dezembro de 2026, Elon Musk sugeriu que computadores quânticos não superariam os clássicos se vivêssemos numa simulação. Sua resposta veio numa discussão sobre o rumor não confirmado de uma prova de P = BQP no MIT. O post original no X estava inacessível durante a verificação, mas a resposta apareceu num espelho público.

## O que está confirmado

Em 2 de dezembro, ONCD, NSA e CISA anunciaram que empresas avançadas de IA haviam comunicado descobertas que afetam parte da criptografia atual. Segundo sua avaliação, ainda não representavam uma ameaça imediata e generalizada. A NSA também pediu que sistemas de segurança nacional acelerassem a migração para a criptografia pós-quântica. Nenhum comunicado confirma uma prova de P = BQP ou a quebra de RSA ou ECC. Até 5 de dezembro, não foi encontrada prova pública da igualdade.

## O significado da equação

P contém problemas de decisão resolvidos em tempo polinomial clássico determinístico; BQP permite computação quântica com erro limitado. Se P = BQP, existiriam algoritmos clássicos polinomiais para fatoração e logaritmos discretos, por meio das versões de decisão dos problemas estudados por Shor em 1995. As hipóteses de dificuldade de RSA, da criptografia de curvas elípticas e de Diffie–Hellman convencional falhariam assintoticamente. Porém, tempo polinomial não é necessariamente prático: n^100 passos podem ser inúteis em tamanhos reais de chaves.

A igualdade não implica P = NP, não quebra automaticamente AES ou esquemas pós-quânticos baseados em reticulados, nem prova que toda tarefa de amostragem quântica pode ser simulada eficientemente por meios clássicos. Ela enfraqueceria um argumento central para ganhos quânticos em problemas de decisão, não todos os usos do hardware.

## Uma simulação não é uma explicação

Um computador clássico externo poderia simular um universo quântico a um custo enorme. Computadores quânticos internos ainda poderiam superar os clássicos internos. O simulador externo também poderia ser quântico ou seguir outra física. A intuição de Musk exige hipóteses adicionais sobre seus recursos e sua relação com nossa computação.

Nem P = BQP nem sua negação resolvem se vivemos numa simulação.

## A consequência prática

A IA poderia descobrir um algoritmo clássico de criptoanálise mais rápido sem resolver essas questões nem esperar um grande computador quântico. Isso torna a migração mais urgente, não justifica pânico. Inventariar dependências, proteger segredos duradouros e planejar atualizações conforme padrões avaliados como ML-KEM, ML-DSA e SLH-DSA do NIST é prudente. Eles não garantem resistência a todas as descobertas futuras. Aja diante do alerta confirmado; reserve o julgamento sobre o rumor.

---

- [Elon Musk (@elonmusk), X reply on simulation and quantum computing, 4 December 2026, status 2128761109532287270](https://x.com/elonmusk/status/2128761109532287270) ([mirror](https://nitter.cf/elonmusk/with_replies)).
- [PQprobe, AI Cryptography Rumors: The Response Is Rotation Either Way, 28 November 2026](https://pqprobe.com/blog/ai-cryptography-rumors-rotation).
- [ONCD, NSA and CISA, Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities, 2 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/).
- [NSA, Immediate Transition to Post-Quantum Cryptography, 2 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/).
- [Peter W. Shor, Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer, 1995](https://arxiv.org/abs/quant-ph/9508027).
- [NIST, Approval of Three Post-Quantum Cryptography Standards, 13 August 2024](https://csrc.nist.gov/news/2024/postquantum-cryptography-fips-approved).
