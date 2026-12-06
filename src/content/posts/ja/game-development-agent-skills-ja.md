---
title: "AIコーディングエージェントにゲーム開発の手引きを"
description: "79のオープンソースのゲーム開発スキルとルーターの評価結果。"
lang: ja
slug: game-development-agent-skills-ja
translationKey: awesome-gamedev-agent-skills-2026
pubDatetime: 2026-12-06T11:30:00+07:00
draft: false
featured: false
tags: [technology]
---

AIコーディングエージェントはゲームのコードを書けます。良いゲームには、エンジンの知識、デザインの判断、一貫したアート、テストも必要です。

Abhishek Barali が作成した [Awesome GameDev Agent Skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) は Apache-2.0 ライセンスで、79の専門スキルと12エンジン用のルーターを提供します。Godot、Unity、Unreal、Ebitengine、Phaser、PixiJS、three.js、Bevy、pygame、LÖVE、Defold、Roblox が対象です。

物理演算、プロシージャル生成、セーブ、レベルデザイン、操作感、UI、パズル、RPG、Steam や itch.io での公開を扱います。[アート制作フロー](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/create-game-assets/SKILL.md) では、ビジュアルの目標、統一されたアセット群、技術的な検査、ライセンスの記録、実際に動くゲーム内での確認を定めています。

## 必要な知識を選ぶ

[ルーター](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/router/SKILL.md) はプロジェクトファイルからエンジンを特定し、固定されたバージョンを確認し、作業に合う指針を選びます。Godot の二段ジャンプなら、全スキルを読み込まず `godot-2d-movement` と `platformer` を組み合わせられます。

## 証拠と限界

[2026年11月11日の評価](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/evals/RESULTS.md) によれば、366件中スキルを起動すべき237件で Claude Opus 5.5 の正しい選択率は98.7%、複数スキルのグループでは80%でした。メンテナーは12エンジン中10のツールチェーンでコード例をテストしたと報告していますが、Unity と Unreal のエディターや Roblox Studio は未検証です。モデルが判定した結果であり、ゲーム品質の向上を示す独立した証拠ではありません。

## 試してみる

オープンな Agent Skills 形式は Codex、Claude Code、Cursor などの対応エージェントをサポートします。`--list` でインストール内容を確認し、第三者の指示を吟味して、可能なら関連スキルだけを導入します。

```bash
npx skills add gamedev-skills/awesome-gamedev-agent-skills
```

同じ機能をスキルあり・なしで実装し、動くビルド、回帰不具合、手作業の修正量を比べましょう。その後、実際のプレイヤーに試してもらいます。スキルはゲームを正しく作る助けになりますが、遊ぶ価値があるかまでは証明できません。
