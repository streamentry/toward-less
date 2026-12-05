---
title: "Si RSA est cassé, qui pourra lire les secrets du passé ?"
description: "Une percée cryptographique ne menace les archives que dans la mesure où les protocoles et les données conservées le permettent."
lang: fr
slug: si-rsa-est-casse
translationKey: when-rsa-breaks-2026
pubDatetime: 2026-12-02T09:04:00+07:00
draft: false
featured: false
tags: [technology]
---

Un télégramme diplomatique intercepté aujourd’hui peut perdre sa valeur demain, ou peser sur une négociation dans dix ans. Si RSA devenait cassable en pratique, pourrait-on le lire ? **Tout dépend de la manière dont les clés de chiffrement ont été établies.**

## Pas de clé universelle

Les anciennes connexions TLS utilisant RSA pour transporter les clés et les courriels chiffrés avec RSA pourraient être exposés si les données nécessaires ont été conservées. TLS 1.3 a supprimé ce transport : casser uniquement la signature RSA ne permet pas de retrouver les anciennes clés de session établies par Diffie–Hellman éphémère sur courbes elliptiques (ECDHE), mais menace l’authentification et les signatures numériques.

Un ordinateur quantique assez puissant pour exécuter l’algorithme de Shor menacerait RSA et la cryptographie classique sur courbes elliptiques. AES-256, avec des clés protégées indépendamment, n’est pas cassé par le même mécanisme. Son utilisation ne suffit toutefois pas à sécuriser un système entier : l’établissement des clés compte.

## La valeur du silence

Un État réalisant cette percée en secret pourrait disposer d’un avantage en matière de renseignement. La révéler encouragerait ses rivaux à migrer vers d’autres systèmes. Garder le secret pourrait donc être rationnel. C’est une hypothèse sur les incitations, pas la preuve qu’un État possède cette capacité.

NIST appelle ce risque rétrospectif « collecter maintenant, déchiffrer plus tard ». Ses normes de 2024 comprennent ML-KEM pour établir les clés, et ML-DSA et SLH-DSA pour les signatures. Elles visent à résister aux attaques quantiques, sans garantie contre toute découverte future.

La question pratique est la durée de confidentialité nécessaire et le temps requis pour remplacer la cryptographie vulnérable. Il faut inventorier les dépendances et protéger en priorité les secrets durables.

---

- [Eric Rescorla, RFC 8446: TLS 1.3 (August 2018), §1.2 and Appendix E.8](https://www.rfc-editor.org/rfc/rfc8446.html)
- [NIST, What Is Post-Quantum Cryptography?](https://www.nist.gov/cybersecurity-and-privacy/what-post-quantum-cryptography)
- [NIST, First three finalized post-quantum standards (13 August 2024)](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards)
