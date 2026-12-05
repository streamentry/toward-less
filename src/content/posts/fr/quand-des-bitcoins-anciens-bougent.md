---
title: "Quand 800 bitcoins anciens bougent, que savons-nous vraiment ?"
description: "Une alerte cryptographique liée à l’IA, des bitcoins dormants et la distinction entre signature valide et propriété légitime."
lang: fr
slug: quand-des-bitcoins-anciens-bougent
translationKey: old-bitcoin-moves-2026
pubDatetime: 2026-12-04T08:00:00+07:00
draft: false
featured: false
tags: [technology]
---

D’après une capture d’une publication de [Galaxy Research (@glxyresearch)][g] du 3 décembre 2026, seize récompenses de minage de 50 BTC datant de décembre 2009 et janvier 2010 ont été transférées pour la première fois : 800 BTC, soit environ 47 millions de dollars au cours indiqué. Elles étaient restées immobiles près de dix-sept ans. Les chiffres viennent de la capture ; le fil original était inaccessible et les transactions n’ont pas été reconstituées indépendamment. [Crypto.news][c] et [Decrypt][d] ont également rapporté ces mouvements en citant l’analyse de Galaxy.

## Une alerte réelle, une faille non démontrée

Le 2 décembre, [l’ONCD, la NSA et la CISA][n] ont confirmé des découvertes assistées par IA affectant la cryptographie existante, sans y voir une menace immédiate et généralisée. [Huit entreprises technologiques][o] ont soutenu l’accélération de la transition vers les normes post-quantiques.

Le même jour, le cryptographe [Filippo Valsorda][v] a évoqué une faiblesse possible des courbes elliptiques de 256 bits. C’est une interprétation, pas une attaque divulguée. Le [RFC 9151 d’avril 2022][r] montre que certains paramètres plus robustes étaient déjà privilégiés.

## Pourquoi la propriété est en jeu

Bitcoin utilise secp256k1 pour les [signatures ECDSA et Schnorr][b]. Si la récupération des clés privées sur cette courbe devenait réalisable, les clés publiques exposées constitueraient un risque. Ethereum partage ce risque pour les signatures de compte ; si des courbes apparentées sont touchées, les signatures des validateurs et certaines preuves pourraient aussi être vulnérables. Le minage et les limites d’émission ne seraient pas automatiquement compromis.

Le [BIP 360 de Bitcoin][p] reste un projet, non une protection post-quantique complète. Le 23 novembre, [Kev Wedderburn de l’Ethereum Foundation][e] a décrit des projets de signatures et d’engagements fondés sur le hachage.

## Ce que le mouvement ne révèle pas

Un propriétaire pourrait changer de mode de conservation en réaction à l’alerte. Autre motif possible : en mai, [Alex Thorn de Galaxy][t] a documenté une action judiciaire à New York revendiquant 39 069 adresses dormantes. L’inclusion de ces seize récompenses n’a pas été vérifiée ici. Les deux médias indiquent que les seize adresses d’origine figuraient dans la plainte. L’historique de minage commun et les transferts vers de nouvelles adresses P2WSH concordent avec une migration coordonnée de la conservation, sans la prouver.

Une transaction valide ne révèle pas si son signataire est le propriétaire initial, un voleur ou un gouvernement. Une capacité étatique secrète est concevable ; rien ne prouve ici une intervention publique.

Des démonstrations indépendantes de récupération de clés ou des dépenses non autorisées confirmées chez des propriétaires sans lien changeraient l’évaluation. En attendant, prenons l’alerte au sérieux sans confondre coïncidence et preuve. La migration doit précéder une attaque réalisable : ensuite, une même signature pourrait représenter le propriétaire comme l’attaquant.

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
