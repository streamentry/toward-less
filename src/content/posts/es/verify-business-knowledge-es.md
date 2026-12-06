---
title: "¿Podemos verificar el conocimiento de un negocio sin dominarlo?"
description: "Una propuesta inspirada en las pruebas de conocimiento cero para crear especificaciones respaldadas por evidencia."
lang: es
slug: verify-business-knowledge-es
translationKey: verify-business-knowledge-2026
pubDatetime: 2026-12-06T11:00:00+07:00
draft: false
featured: false
tags: [technology]
---

Un ingeniero que debe automatizar un proceso de importación y exportación se enfrenta a un dilema. Aprender todo el oficio lleva tiempo, pero programar a partir de una especificación incompleta puede salir caro. ¿Puede comprobar que está lista sin convertirse en experto del sector?

## Lo que enseña el conocimiento cero

En el [artículo de Goldwasser, Micali y Rackoff de 1989][zk], una prueba de conocimiento cero establece una proposición formal sin transmitir conocimiento adicional aparte de su veracidad. La analogía es útil: verificar una afirmación y descubrirla pueden ser tareas distintas.

Pero los requisitos de negocio no son proposiciones matemáticas con un modelo formal acordado. Un documento coherente puede omitir una excepción aduanera que ningún revisor conoce. Inspeccionarlo por sí solo no permite establecer que cubre todo el negocio.

## Una especificación acompañada de evidencia

Propongamos un contrato de entrega. Antes de implementar, cada flujo debería aportar:

- Alcance delimitado, actores, entradas, salidas y transiciones de estado, incluidas las excepciones.
- Reglas explícitas, fuentes, responsables y registro de supuestos pendientes.
- Pruebas de aceptación concretas con resultados esperados, incluidos los casos de fallo.
- Evidencia independiente: transacciones históricas representativas, normas autorizadas y confirmación de expertos.

El ingeniero comprueba la coherencia y la posibilidad de realizar pruebas; el responsable del negocio contrasta el modelo con la realidad. El [manual de ingeniería de sistemas de la NASA, sección 2.4][nasa], distingue de forma similar entre verificar la conformidad con los requisitos y validar la idoneidad para el uso previsto.

## El experimento

Elige un flujo acotado, como aprobar un envío. Pide al experto casos y reserva algunos históricos para pruebas independientes. El equipo técnico implementa el contrato, compara los resultados con los casos reservados e investiga las discrepancias con el experto. Superar las pruebas aporta evidencia dentro de ese alcance, no demuestra una exhaustividad universal.

Es una propuesta, no una garantía criptográfica. Los ingenieros aún necesitan conocimiento suficiente para cuestionar supuestos y detectar comportamientos inseguros. A medida que la IA reduce el esfuerzo de programación, quizá sea cada vez más escasa la capacidad de convertir conocimiento tácito del negocio en especificaciones comprobables y respaldadas por evidencia. El objetivo es el mínimo conocimiento necesario, no el conocimiento cero.

[zk]: https://doi.org/10.1137/0218012 "Shafi Goldwasser, Silvio Micali and Charles Rackoff, The Knowledge Complexity of Interactive Proof Systems (February 1989)"
[nasa]: https://www.nasa.gov/reference/2-4-distinctions-between-product-verification-and-product-validation/ "NASA Systems Engineering Handbook, Section 2.4: Distinctions between Product Verification and Product Validation"
