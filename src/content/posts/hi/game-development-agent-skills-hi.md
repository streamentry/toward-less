---
title: "AI कोडिंग एजेंट के लिए गेम विकास की मार्गदर्शिका"
description: "79 ओपन-सोर्स गेम विकास स्किल और राउटर के मूल्यांकन के प्रमाण।"
lang: hi
slug: game-development-agent-skills-hi
translationKey: awesome-gamedev-agent-skills-2026
pubDatetime: 2026-12-06T11:30:00+07:00
draft: false
featured: false
tags: [technology]
---

AI कोडिंग एजेंट गेम का कोड लिख सकते हैं। अच्छा गेम बनाने के लिए इंजन का ज्ञान, डिज़ाइन की समझ, सुसंगत कला और परीक्षण भी चाहिए।

Abhishek Barali का [Awesome GameDev Agent Skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) Apache-2.0 लाइसेंस के तहत 79 विशेष स्किल और 12 इंजनों का राउटर देता है: Godot, Unity, Unreal, Ebitengine, Phaser, PixiJS, three.js, Bevy, pygame, LÖVE, Defold और Roblox।

इसमें भौतिकी, प्रक्रियात्मक जनरेशन, सेव, लेवल डिज़ाइन, खेलने का अनुभव, UI, पहेलियां, RPG और Steam या itch.io पर प्रकाशन शामिल हैं। [कला निर्माण प्रक्रिया](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/create-game-assets/SKILL.md) दृश्य लक्ष्य, सुसंगत एसेट समूह, तकनीकी जांच, लाइसेंस रिकॉर्ड और चलते गेम में निरीक्षण निर्धारित करती है।

## सही ज्ञान चुनना

[राउटर](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/router/SKILL.md) प्रोजेक्ट फ़ाइलों से इंजन पहचानता है, निर्धारित संस्करण जांचता है और काम के अनुसार मार्गदर्शन चुनता है। Godot में डबल जंप के लिए पूरे संग्रह की बजाय `godot-2d-movement` और `platformer` साथ इस्तेमाल हो सकते हैं।

## प्रमाण और सीमाएं

[11 नवंबर 2026 के मूल्यांकन](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/evals/RESULTS.md) में 366 प्रॉम्प्ट में से स्किल सक्रिय करने वाले 237 पर Claude Opus 5.5 ने 98.7% सही चयन किया; कई स्किल वाले समूह में 80%। रखरखावकर्ताओं के अनुसार 12 में से 10 इंजन की टूलचेन पर उदाहरण जांचे गए, लेकिन Unity और Unreal एडिटर तथा Roblox Studio नहीं। मॉडल से आंके गए ये परिणाम बेहतर गेम का स्वतंत्र प्रमाण नहीं हैं।

## आज़माएं

खुला Agent Skills फ़ॉर्मेट Codex, Claude Code, Cursor और अन्य संगत एजेंटों का समर्थन करता है। `--list` से इंस्टॉलेशन देखें, तीसरे पक्ष के निर्देश जांचें और संभव हो तो सिर्फ संबंधित स्किल इंस्टॉल करें।

```bash
npx skills add gamedev-skills/awesome-gamedev-agent-skills
```

एक ही फीचर को स्किल के साथ और बिना बनाकर काम करने वाले बिल्ड, रिग्रेशन और मैन्युअल सुधार मापें। फिर वास्तविक खिलाड़ियों को आज़माने दें। स्किल गेम सही ढंग से बनाने में मदद कर सकती हैं, लेकिन यह साबित नहीं करतीं कि गेम खेलने लायक है।
