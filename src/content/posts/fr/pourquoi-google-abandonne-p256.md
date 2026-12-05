---
title: "Pourquoi Google abandonne P-256 mais conserve P-384"
description: "Une politique de sécurité concrète est plus instructive qu'une rumeur sur la fin de la cryptographie elliptique."
lang: fr
slug: pourquoi-google-abandonne-p256
translationKey: google-p256-p384-2026
pubDatetime: 2026-12-05T00:00:00+07:00
draft: false
featured: false
tags: [technology]
---

Le 4 décembre 2026, Martin Shkreli a relayé des affirmations de son Godel Terminal : une rupture pratique de P-256 et une prédiction, attribuée à un dirigeant technologique anonyme, selon laquelle les courbes elliptiques seraient bientôt faciles à casser. [OfficeChai a rapporté les affirmations sur P-256 et P = BQP le 5 décembre][rumor]. La prédiction figure dans une capture de sa publication ; le message original et sa source n'ont pas pu être vérifiés indépendamment. Le [communiqué antérieur du gouvernement américain][nsa] confirme des découvertes affectant la cryptographie existante, non l'attaque ou la preuve mathématique évoquées.

## Ce que Google change réellement

Le 3 décembre, [l'équipe de sécurité de Chrome][chrome] a annoncé son intention de ne plus faire confiance aux clés P-256 des autorités de certification (CA) à compter du 15 mars 2027. C'est une échéance de politique de sécurité, pas une date d'attaque prévue. [Google Trust Services][gts] prévoit de suspendre l'émission de certificats ECDSA jusqu'au déploiement de clés intermédiaires P-384 ou plus robustes ; aucun changement immédiat de l'émission RSA n'a été annoncé.

P-384 est aussi une courbe elliptique. Sous les attaques classiques conventionnelles, les [estimations du NIST][nist] attribuent à P-256 une sécurité de 128 bits et à P-384 de 192 bits, soit un écart d'environ 2^64 dans le travail estimé. Un nouvel algorithme pourrait bouleverser ce rapport. Conserver provisoirement la plus grande courbe est cohérent avec une inquiétude concernant les plus petites, sans prouver que celles-ci sont toutes compromises ni que les grandes resteront sûres.

## Qu'est-ce qui changerait le diagnostic ?

Une preuve de P = BQP impliquerait, via le [résultat de Shor][shor], des algorithmes classiques en temps polynomial pour la factorisation et les logarithmes discrets, notamment. Un temps polynomial n'est pas forcément une vitesse exploitable. Aucune preuve publique n'a été trouvée.

[Bitcoin][btc] et les [transactions Ethereum ordinaires][eth] utilisent secp256k1, non P-256. Une attaque propre à P-256 pourrait les épargner. Une attaque générale contre les logarithmes discrets sur des courbes de taille comparable pourrait menacer la propriété, surtout lorsque les clés publiques sont exposées. Les CA peuvent changer de type de clé ; une migration de blockchain demande aussi un consensus, des portefeuilles compatibles et l'action des détenteurs actuels.

La preuve manquante la plus utile serait une caractérisation fiable des courbes touchées et du coût de calcul. En attendant, accélérons une migration cryptographique évaluée, sans prendre une échéance, une source anonyme ou un changement de politique pour une rupture démontrée.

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
