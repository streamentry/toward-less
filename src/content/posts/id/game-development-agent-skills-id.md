---
title: "Panduan pengembangan gim untuk agen coding AI"
description: "79 skill pengembangan gim sumber terbuka dan bukti mengenai router-nya."
lang: id
slug: game-development-agent-skills-id
translationKey: awesome-gamedev-agent-skills-2026
pubDatetime: 2026-12-06T11:30:00+07:00
draft: false
featured: false
tags: [technology]
---

Agen coding AI mampu menulis kode gim. Gim yang baik juga membutuhkan pengetahuan engine, penilaian desain, seni yang konsisten, dan pengujian.

[Awesome GameDev Agent Skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) karya Abhishek Barali berlisensi Apache-2.0 menyediakan 79 skill khusus dan router untuk 12 engine: Godot, Unity, Unreal, Ebitengine, Phaser, PixiJS, three.js, Bevy, pygame, LÖVE, Defold, dan Roblox.

Katalognya mencakup fisika, pembuatan konten prosedural, penyimpanan, desain level, respons kontrol, UI, teka-teki, RPG, serta penerbitan ke Steam atau itch.io. [Alur produksi seni](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/create-game-assets/SKILL.md) menentukan target visual, kelompok aset yang konsisten, pemeriksaan teknis, catatan lisensi, serta inspeksi di gim yang berjalan.

## Memilih pengetahuan yang relevan

[Router](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/router/SKILL.md) mengenali engine dari berkas proyek, memeriksa versi yang ditetapkan, dan memilih panduan sesuai tugas. Lompatan ganda di Godot dapat menggabungkan `godot-2d-movement` dan `platformer` tanpa memuat seluruh katalog.

## Bukti dan keterbatasan

[Evaluasi 11 November 2026](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/evals/RESULTS.md) melaporkan ketepatan pemilihan 98,7% dengan Claude Opus 5.5 pada 237 dari 366 prompt yang seharusnya memicu skill; kelompok multiskill mencapai 80%. Pengelola melaporkan pengujian contoh kode pada toolchain 10 dari 12 engine, tetapi bukan editor Unity atau Unreal maupun Roblox Studio. Hasil yang dinilai model ini bukan bukti independen tentang gim yang lebih baik.

## Coba

Format terbuka Agent Skills mendukung Codex, Claude Code, Cursor dan agen lain yang kompatibel. Gunakan `--list` untuk melihat instalasi, periksa instruksi pihak ketiga, dan pasang hanya skill yang relevan jika memungkinkan.

```bash
npx skills add gamedev-skills/awesome-gamedev-agent-skills
```

Bandingkan fitur yang sama dengan dan tanpa skill: ukur build yang berjalan, regresi, serta perbaikan manual. Lalu biarkan pemain sungguhan mencobanya. Skill dapat membantu agen membuat gim dengan benar, tetapi tidak membuktikan gim tersebut layak dimainkan.
