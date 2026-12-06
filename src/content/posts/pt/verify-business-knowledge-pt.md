---
title: "É possível verificar o conhecimento de um negócio sem dominá-lo?"
description: "Uma abordagem inspirada em provas de conhecimento zero para especificações testáveis e sustentadas por evidências."
lang: pt
slug: verify-business-knowledge-pt
translationKey: verify-business-knowledge-2026
pubDatetime: 2026-12-06T11:00:00+07:00
draft: false
featured: false
tags: [technology]
---

Um engenheiro encarregado de automatizar um processo de importação e exportação enfrenta um dilema. Aprender todo o negócio leva tempo, mas programar a partir de uma especificação incompleta pode sair caro. É possível verificar se ela está pronta sem se tornar especialista no setor?

## O que o conhecimento zero nos ensina

No [artigo de Goldwasser, Micali e Rackoff de 1989][zk], uma prova de conhecimento zero estabelece uma proposição formal sem transmitir conhecimento adicional além de sua veracidade. A analogia é útil: verificar uma afirmação pode ser um trabalho diferente de descobri-la.

Mas requisitos de negócio não são proposições matemáticas com um modelo formal acordado. Um documento coerente pode omitir uma exceção aduaneira desconhecida por todos os revisores. Examinar apenas esse documento não permite estabelecer que ele abrange todo o negócio.

## Uma especificação que carrega suas evidências

Consideremos um contrato de entrega. Antes da implementação, cada fluxo deve fornecer:

- Escopo delimitado, atores, entradas, saídas e transições de estado, inclusive exceções.
- Regras explícitas, fontes, responsáveis e registro de hipóteses ainda não resolvidas.
- Testes de aceitação concretos com resultados esperados, inclusive casos de falha.
- Evidências independentes: transações históricas representativas, normas oficiais e confirmação de especialistas.

O engenheiro verifica a coerência e a possibilidade de testar; o responsável pelo negócio confronta o modelo com a realidade. O [manual de engenharia de sistemas da NASA, seção 2.4][nasa], faz distinção semelhante entre verificar a conformidade com os requisitos e validar a adequação ao uso pretendido.

## O experimento

Escolha um fluxo limitado, como aprovar uma remessa. Peça casos ao especialista e reserve alguns casos históricos para testes independentes. A equipe de engenharia implementa o contrato, compara resultados com os casos reservados e investiga divergências com o especialista. Passar nos testes é evidência naquele escopo, não prova de completude universal.

É uma proposta, não uma garantia criptográfica. Engenheiros ainda precisam de conhecimento suficiente para questionar hipóteses e identificar comportamentos inseguros. À medida que a IA reduz o esforço de programação, pode se tornar mais rara a capacidade de transformar conhecimento tácito do negócio em especificações testáveis e sustentadas por evidências. O objetivo é o mínimo de conhecimento necessário, não conhecimento zero.

[zk]: https://doi.org/10.1137/0218012 "Shafi Goldwasser, Silvio Micali and Charles Rackoff, The Knowledge Complexity of Interactive Proof Systems (February 1989)"
[nasa]: https://www.nasa.gov/reference/2-4-distinctions-between-product-verification-and-product-validation/ "NASA Systems Engineering Handbook, Section 2.4: Distinctions between Product Verification and Product Validation"
