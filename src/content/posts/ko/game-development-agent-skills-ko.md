---
title: "AI 코딩 에이전트를 위한 게임 개발 안내서"
description: "79개의 오픈 소스 게임 개발 스킬과 라우터의 평가 근거."
lang: ko
slug: game-development-agent-skills-ko
translationKey: awesome-gamedev-agent-skills-2026
pubDatetime: 2026-12-06T11:30:00+07:00
draft: false
featured: false
tags: [technology]
---

AI 코딩 에이전트는 게임 코드를 작성할 수 있습니다. 좋은 게임에는 엔진 지식, 디자인 판단, 일관된 아트와 테스트도 필요합니다.

Abhishek Barali가 만든 [Awesome GameDev Agent Skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills)는 Apache-2.0 라이선스로 79개의 전문 스킬과 12개 엔진용 라우터를 제공합니다. Godot, Unity, Unreal, Ebitengine, Phaser, PixiJS, three.js, Bevy, pygame, LÖVE, Defold, Roblox가 포함됩니다.

물리, 절차적 생성, 저장, 레벨 디자인, 조작감, UI, 퍼즐, RPG, Steam 또는 itch.io 출시를 다룹니다. [아트 제작 과정](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/create-game-assets/SKILL.md)은 시각적 목표, 일관된 에셋 묶음, 기술 검사, 라이선스 기록, 실행 중인 게임에서의 검토를 규정합니다.

## 관련 지식 선택하기

[라우터](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/router/SKILL.md)는 프로젝트 파일에서 엔진을 파악하고 고정 버전을 확인한 뒤 작업 지침을 선택합니다. Godot의 이단 점프는 전체 목록 대신 `godot-2d-movement`와 `platformer`를 조합할 수 있습니다.

## 근거와 한계

[2026년 11월 11일 평가](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/evals/RESULTS.md)에 따르면 전체 366개 중 스킬을 활성화해야 하는 237개 프롬프트에서 Claude Opus 5.5의 올바른 선택 비율은 98.7%, 여러 스킬이 필요한 하위 집합은 80%였습니다. 유지보수자는 12개 엔진 중 10개의 툴체인에서 예제 코드를 테스트했다고 보고했지만 Unity와 Unreal 에디터 및 Roblox Studio는 테스트하지 않았습니다. 모델이 판정한 결과는 더 좋은 게임에 대한 독립적 증거가 아닙니다.

## 사용해 보기

공개 Agent Skills 형식은 Codex, Claude Code, Cursor 등 호환 에이전트를 지원합니다. `--list`로 설치 내용을 미리 보고, 제3자 지침을 확인하고, 가능하면 관련 스킬만 설치하세요.

```bash
npx skills add gamedev-skills/awesome-gamedev-agent-skills
```

동일한 기능을 스킬 사용 여부에 따라 구현해 동작하는 빌드, 회귀 버그, 수동 수정량을 비교하세요. 그런 다음 실제 플레이어에게 테스트를 맡기세요. 스킬은 게임을 올바르게 만드는 데 도움이 될 수 있지만 플레이할 가치가 있는지는 증명하지 못합니다.
