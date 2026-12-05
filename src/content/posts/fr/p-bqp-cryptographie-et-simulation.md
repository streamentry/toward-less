---
title: "Si P = BQP, qu'est-ce qui cède vraiment ?"
description: "Une rumeur mathématique, une alerte de sécurité réelle et une déduction injustifiée sur la simulation."
lang: fr
slug: p-bqp-cryptographie-et-simulation
translationKey: p-bqp-cryptography-simulation-2026
pubDatetime: 2026-12-05T07:20:00+07:00
draft: false
featured: false
tags: [technology]
---

Le 4 décembre 2026, Elon Musk a suggéré que les ordinateurs quantiques ne surpasseraient pas les ordinateurs classiques si nous vivions dans une simulation. Il répondait à une discussion sur la rumeur non confirmée d'une preuve de P = BQP au MIT. Le message original sur X était inaccessible lors de la vérification, mais la réponse figurait sur un miroir public.

## Ce qui est confirmé

Le 2 décembre, l'ONCD, la NSA et la CISA ont annoncé que des entreprises d'IA avancée avaient communiqué des découvertes touchant certains systèmes cryptographiques actuels. Selon leur évaluation, elles ne constituaient pas encore une menace immédiate et généralisée. La NSA a également demandé aux systèmes de sécurité nationale d'accélérer la transition vers la cryptographie post-quantique. Aucun communiqué ne confirme une preuve de P = BQP ni une rupture de RSA ou de la cryptographie sur courbes elliptiques (ECC). Au 5 décembre, aucune preuve publique de l'égalité n'a été trouvée.

## Ce que signifierait l'égalité

P regroupe les problèmes de décision résolubles en temps polynomial classique déterministe ; BQP autorise le calcul quantique à erreur bornée. Si P = BQP, il existerait des algorithmes classiques polynomiaux pour la factorisation et les logarithmes discrets via les versions décisionnelles des problèmes étudiés par Shor en 1995. Les hypothèses de difficulté de RSA, d'ECC et de Diffie–Hellman classique céderaient asymptotiquement. Mais un temps polynomial n'est pas forcément pratique : n^100 étapes pourraient rester inutilisables aux tailles de clés réelles.

L'égalité n'implique pas P = NP, ne casse pas automatiquement AES ou les systèmes post-quantiques à base de réseaux euclidiens, et ne prouve pas que tout échantillonnage quantique est simulable classiquement de manière efficace. Elle affaiblirait un argument central sur les gains quantiques pour les problèmes de décision, pas tous les usages du matériel.

## Une simulation n'est pas une explication

Un ordinateur classique externe pourrait simuler un univers quantique à un coût immense. Les ordinateurs quantiques internes pourraient encore surpasser les ordinateurs classiques internes. Le simulateur externe pourrait aussi être quantique ou obéir à une autre physique. L'intuition de Musk requiert des hypothèses supplémentaires sur ses ressources et leur rapport à nos calculs.

Ni P = BQP ni sa négation ne tranchent la question de la simulation.

## La conséquence pratique

L'IA pourrait découvrir un algorithme classique de cryptanalyse plus rapide sans résoudre ces questions ni attendre un grand ordinateur quantique. Cela rend la migration plus urgente, sans justifier la panique. Inventorions les dépendances, protégeons les secrets durables et préparons les mises à niveau selon des normes évaluées comme ML-KEM, ML-DSA et SLH-DSA du NIST. Elles ne garantissent pas la résistance à toute découverte future. Agissons sur l'alerte confirmée ; réservons notre jugement sur la rumeur.

---

- [Elon Musk (@elonmusk), X reply on simulation and quantum computing, 4 December 2026, status 2128761109532287270](https://x.com/elonmusk/status/2128761109532287270) ([mirror](https://nitter.cf/elonmusk/with_replies)).
- [PQprobe, AI Cryptography Rumors: The Response Is Rotation Either Way, 28 November 2026](https://pqprobe.com/blog/ai-cryptography-rumors-rotation).
- [ONCD, NSA and CISA, Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities, 2 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/).
- [NSA, Immediate Transition to Post-Quantum Cryptography, 2 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/).
- [Peter W. Shor, Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer, 1995](https://arxiv.org/abs/quant-ph/9508027).
- [NIST, Approval of Three Post-Quantum Cryptography Standards, 13 August 2024](https://csrc.nist.gov/news/2024/postquantum-cryptography-fips-approved).
