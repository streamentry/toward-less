---
title: "Panduan pembangunan permainan untuk ejen pengekodan AI"
description: "79 kemahiran pembangunan permainan sumber terbuka dan bukti penilaian penghala."
lang: ms
slug: game-development-agent-skills-ms
translationKey: awesome-gamedev-agent-skills-2026
pubDatetime: 2026-12-06T11:30:00+07:00
draft: false
featured: false
tags: [technology]
---

Ejen AI boleh menulis kod permainan. Permainan yang baik juga memerlukan pengetahuan enjin, pertimbangan reka bentuk, seni yang konsisten dan pengujian.

[Awesome GameDev Agent Skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) ciptaan Abhishek Barali berlesen Apache-2.0 menyediakan 79 kemahiran khusus dan penghala bagi 12 enjin: Godot, Unity, Unreal, Ebitengine, Phaser, PixiJS, three.js, Bevy, pygame, LÖVE, Defold dan Roblox.

Katalog meliputi fizik, penjanaan prosedural, simpanan, reka bentuk aras, rasa kawalan, UI, teka-teki, RPG dan penerbitan ke Steam atau itch.io. [Aliran kerja seni](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/create-game-assets/SKILL.md) menetapkan sasaran visual, kumpulan aset seragam, semakan teknikal, rekod lesen dan pemeriksaan dalam permainan yang sedang berjalan.

## Memilih pengetahuan berkaitan

[Penghala](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/router/SKILL.md) mengenal pasti enjin melalui fail projek, menyemak versi yang ditetapkan dan memilih panduan mengikut tugas. Lompatan berganda dalam Godot boleh menggabungkan `godot-2d-movement` dan `platformer` tanpa memuatkan seluruh katalog.

## Bukti dan batasan

[Penilaian 11 November 2026](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/evals/RESULTS.md) melaporkan pemilihan tepat 98.7% dengan Claude Opus 5.5 pada 237 prom yang sepatutnya mencetuskan kemahiran daripada 366 prom; subset berbilang kemahiran mencapai 80%. Penyelenggara melaporkan contoh kod diuji menggunakan set alat 10 daripada 12 enjin, tetapi bukan editor Unity atau Unreal dan Roblox Studio. Hasil dinilai model ini bukan bukti bebas bahawa permainan lebih baik.

## Cuba

Format terbuka Agent Skills menyokong Codex, Claude Code, Cursor dan ejen serasi lain. Gunakan `--list` untuk melihat pemasangan, teliti arahan pihak ketiga dan pasang hanya kemahiran berkaitan jika boleh.

```bash
npx skills add gamedev-skills/awesome-gamedev-agent-skills
```

Bandingkan ciri yang sama dengan dan tanpa kemahiran: ukur binaan berfungsi, regresi dan pembetulan manual. Kemudian biarkan pemain sebenar mencubanya. Kemahiran boleh membantu membina permainan dengan betul, tetapi tidak membuktikan permainan itu berbaloi dimainkan.
