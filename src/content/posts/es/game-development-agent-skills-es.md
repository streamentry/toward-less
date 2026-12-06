---
title: "Un manual de desarrollo de juegos para tu agente de IA"
description: "79 habilidades abiertas de desarrollo de juegos y la evidencia sobre su enrutador."
lang: es
slug: game-development-agent-skills-es
translationKey: awesome-gamedev-agent-skills-2026
pubDatetime: 2026-12-06T11:30:00+07:00
draft: false
featured: false
tags: [technology]
---

Los agentes de IA pueden escribir código de videojuegos. Un buen juego exige además conocer el motor, criterio de diseño, arte coherente y pruebas.

[Awesome GameDev Agent Skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills), creado por Abhishek Barali bajo licencia Apache-2.0, ofrece 79 habilidades especializadas y un enrutador para 12 motores: Godot, Unity, Unreal, Ebitengine, Phaser, PixiJS, three.js, Bevy, pygame, LÖVE, Defold y Roblox.

El catálogo cubre física, generación procedural, guardado, diseño de niveles, sensaciones de juego, interfaces, puzles, RPG y publicación en Steam o itch.io. El [flujo artístico](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/create-game-assets/SKILL.md) define objetivos visuales, familias coherentes de recursos, controles técnicos, registros de licencias e inspección en el juego en ejecución.

## Elegir el conocimiento pertinente

El [enrutador](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/router/SKILL.md) identifica el motor por los archivos del proyecto, verifica su versión fijada y elige instrucciones para la tarea. Un doble salto en Godot puede combinar `godot-2d-movement` y `platformer` sin cargar todo el catálogo.

## Evidencia y límites

La [evaluación del 11 de noviembre de 2026](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/evals/RESULTS.md) informa del 98,7% de selección correcta con Claude Opus 5.5 en 237 peticiones que debían activar habilidades, de un total de 366; el subconjunto multihabilidad obtuvo el 80%. Los mantenedores indican que probaron ejemplos con herramientas de 10 de 12 motores, pero no los editores Unity o Unreal ni Roblox Studio. Son resultados juzgados por modelos, no evidencia independiente de mejores juegos.

## Pruébalo

El formato abierto Agent Skills admite Codex, Claude Code, Cursor y otros agentes compatibles. Previsualiza la instalación con `--list`, revisa las instrucciones de terceros e instala solo las habilidades pertinentes cuando sea posible.

```bash
npx skills add gamedev-skills/awesome-gamedev-agent-skills
```

Compara la misma función con y sin habilidades: mide compilaciones funcionales, regresiones y correcciones manuales. Después deja que jugadores reales la prueben. Las habilidades pueden ayudar a construir juegos correctamente; no demuestran que merezca la pena jugarlos.
