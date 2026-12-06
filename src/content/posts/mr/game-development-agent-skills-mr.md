---
title: "AI कोडिंग एजंटसाठी गेम विकासाची मार्गदर्शिका"
description: "79 खुल्या स्रोताची गेम विकास कौशल्ये आणि राउटरच्या मूल्यमापनाचे पुरावे."
lang: mr
slug: game-development-agent-skills-mr
translationKey: awesome-gamedev-agent-skills-2026
pubDatetime: 2026-12-06T11:30:00+07:00
draft: false
featured: false
tags: [technology]
---

AI कोडिंग एजंट गेमचा कोड लिहू शकतात. चांगल्या गेमसाठी इंजिनचे ज्ञान, डिझाइनचा विवेक, सुसंगत कला आणि चाचणीही आवश्यक आहे.

Abhishek Barali यांनी तयार केलेला [Awesome GameDev Agent Skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) Apache-2.0 परवान्याखाली 79 विशेष कौशल्ये आणि 12 इंजिनांसाठी राउटर पुरवतो: Godot, Unity, Unreal, Ebitengine, Phaser, PixiJS, three.js, Bevy, pygame, LÖVE, Defold आणि Roblox.

संग्रहात भौतिकशास्त्र, प्रक्रियात्मक निर्मिती, गेम सेव्ह, पातळीची रचना, नियंत्रणाचा अनुभव, UI, कोडी, RPG आणि Steam किंवा itch.io वर प्रकाशन आहे. [दृश्यसंपदा निर्मिती प्रक्रिया](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/create-game-assets/SKILL.md) दृश्य ध्येय, सुसंगत अॅसेटचे गट, तांत्रिक तपासणी, परवान्यांची नोंद आणि चालणाऱ्या गेममध्ये निरीक्षण निश्चित करते.

## संबंधित ज्ञान निवडणे

[राउटर](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/router/SKILL.md) प्रकल्पाच्या फाइलवरून इंजिन ओळखतो, निश्चित आवृत्ती तपासतो आणि कामाचे मार्गदर्शन निवडतो. Godot मधील दुहेरी उडीसाठी संपूर्ण संग्रहाऐवजी `godot-2d-movement` आणि `platformer` एकत्र वापरता येतात.

## पुरावे आणि मर्यादा

[11 नोव्हेंबर 2026 च्या मूल्यमापनात](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/evals/RESULTS.md) 366 पैकी कौशल्य सक्रिय होणे अपेक्षित असलेल्या 237 प्रॉम्प्टवर Claude Opus 5.5 ने 98.7% योग्य निवड केली; अनेक कौशल्यांच्या उपसंचात 80% मिळाले. देखभालकर्त्यांनी 12 पैकी 10 इंजिनांच्या साधनसंचांवर कोडची उदाहरणे तपासल्याचे सांगितले, पण Unity व Unreal एडिटर किंवा Roblox Studio तपासले नाहीत. मॉडेलने केलेले हे मूल्यमापन चांगल्या गेमचा स्वतंत्र पुरावा नाही.

## वापरून पाहा

खुले Agent Skills स्वरूप Codex, Claude Code, Cursor आणि इतर सुसंगत एजंटना समर्थन देते. `--list` वापरून स्थापना आधी पहा, तृतीय पक्षाच्या सूचना तपासा आणि शक्य असल्यास फक्त संबंधित कौशल्ये स्थापित करा.

```bash
npx skills add gamedev-skills/awesome-gamedev-agent-skills
```

तेच वैशिष्ट्य कौशल्यांसह व त्यांशिवाय तयार करा: चालणारे बिल्ड, पुन्हा उद्भवणारे दोष आणि हाताने केलेल्या सुधारणा मोजा. नंतर खऱ्या खेळाडूंना खेळू द्या. कौशल्ये गेम योग्य रीतीने बनवायला मदत करू शकतात, पण गेम खेळण्यासारखा आहे हे सिद्ध करत नाहीत.
