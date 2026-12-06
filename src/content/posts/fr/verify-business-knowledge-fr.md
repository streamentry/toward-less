---
title: "Peut-on vérifier les connaissances métier sans les maîtriser ?"
description: "Une approche inspirée des preuves à divulgation nulle pour des spécifications testables et étayées."
lang: fr
slug: verify-business-knowledge-fr
translationKey: verify-business-knowledge-2026
pubDatetime: 2026-12-06T11:00:00+07:00
draft: false
featured: false
tags: [technology]
---

Un ingénieur chargé d'automatiser un processus d'import-export fait face à un dilemme. Apprendre tout le métier prend du temps, mais coder à partir d'une spécification incomplète peut coûter cher. Peut-il vérifier qu'elle est prête sans devenir expert du domaine ?

## Ce que nous apprend la divulgation nulle

Dans [l'article de Goldwasser, Micali et Rackoff de 1989][zk], une preuve à divulgation nulle de connaissance établit une proposition formelle sans transmettre de connaissance supplémentaire au-delà de sa véracité. L'analogie est utile : vérifier une affirmation et la découvrir peuvent être deux tâches distinctes.

Mais les exigences métier ne sont pas des propositions mathématiques dotées d'un modèle formel convenu. Un document cohérent peut omettre une exception douanière que personne parmi ses relecteurs ne connaît. Examiner ce document seul ne permet pas d'établir qu'il couvre toute l'activité.

## Une spécification accompagnée de ses preuves

Proposons un contrat de transfert. Avant la mise en œuvre, chaque processus devrait fournir :

- Un périmètre délimité, les acteurs, entrées, sorties et transitions d'état, exceptions comprises.
- Des règles explicites, leurs sources, les responsables et un relevé des hypothèses non résolues.
- Des tests d'acceptation concrets avec les résultats attendus, y compris les cas d'échec.
- Des éléments indépendants : transactions historiques représentatives, règles faisant autorité et confirmation par des experts.

L'ingénieur vérifie la cohérence et la testabilité ; le responsable métier confronte le modèle à la réalité. Le [manuel d'ingénierie système de la NASA, section 2.4][nasa], distingue de manière analogue la vérification de conformité aux exigences et la validation de l'adéquation à l'usage prévu.

## L'expérience

Choisir un processus limité, par exemple l'approbation d'une expédition. Demander des cas à l'expert et réserver quelques cas historiques pour des tests indépendants. L'équipe technique réalise le contrat, compare ses résultats aux cas réservés et examine les écarts avec l'expert. La réussite constitue un élément de preuve dans ce périmètre, pas une preuve d'exhaustivité universelle.

C'est une proposition, non une garantie cryptographique. Les ingénieurs ont toujours besoin de connaissances suffisantes pour remettre en question les hypothèses et déceler les comportements dangereux. À mesure que l'IA réduit l'effort de programmation, le savoir-faire rare pourrait devenir la transformation de connaissances métier tacites en spécifications testables et étayées. L'objectif est la connaissance minimale nécessaire, non la connaissance nulle.

[zk]: https://doi.org/10.1137/0218012 "Shafi Goldwasser, Silvio Micali and Charles Rackoff, The Knowledge Complexity of Interactive Proof Systems (February 1989)"
[nasa]: https://www.nasa.gov/reference/2-4-distinctions-between-product-verification-and-product-validation/ "NASA Systems Engineering Handbook, Section 2.4: Distinctions between Product Verification and Product Validation"
