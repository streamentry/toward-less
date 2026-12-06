---
title: "دليل تطوير الألعاب لوكيل البرمجة بالذكاء الاصطناعي"
description: "79 مهارة مفتوحة المصدر لتطوير الألعاب وأدلة تقييم الموجّه."
lang: ar
slug: game-development-agent-skills-ar
translationKey: awesome-gamedev-agent-skills-2026
pubDatetime: 2026-12-06T11:30:00+07:00
draft: false
featured: false
tags: [technology]
---

يمكن لوكلاء البرمجة بالذكاء الاصطناعي كتابة شيفرة الألعاب. لكن صنع لعبة جيدة يتطلب أيضًا معرفة المحرك وحسن الحكم في التصميم وفنًا متناسقًا واختبارات.

يوفر مشروع [Awesome GameDev Agent Skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) الذي أنشأه Abhishek Barali بترخيص Apache-2.0 عددًا قدره 79 مهارة متخصصة وموجّهًا لـ12 محركًا: Godot وUnity وUnreal وEbitengine وPhaser وPixiJS وthree.js وBevy وpygame وLÖVE وDefold وRoblox.

يشمل الفهرس الفيزياء والتوليد الإجرائي والحفظ وتصميم المراحل والإحساس باللعب والواجهات والألغاز وألعاب تقمص الأدوار والنشر على Steam أو itch.io. ويحدد [سير العمل الفني](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/create-game-assets/SKILL.md) هدفًا بصريًا ومجموعات أصول متناسقة وفحوصًا تقنية وتوثيق التراخيص ومعاينة داخل اللعبة أثناء تشغيلها.

## اختيار المعرفة المناسبة

يتعرف [الموجّه](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/router/SKILL.md) على المحرك من ملفات المشروع ويتحقق من إصداره المحدد ويختار إرشادات المهمة. ويمكن لتنفيذ قفزة مزدوجة في Godot الجمع بين `godot-2d-movement` و`platformer` بدل تحميل الفهرس بأكمله.

## الأدلة والحدود

يفيد [تقييم 11 نوفمبر 2026](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/evals/RESULTS.md) بأن Claude Opus 5.5 حقق اختيارًا صحيحًا بنسبة 98.7% في 237 طلبًا يفترض أن تفعّل مهارة ضمن 366 طلبًا؛ وبلغت النسبة 80% للطلبات متعددة المهارات. ويذكر القائمون على المشروع اختبار أمثلة باستخدام أدوات 10 من 12 محركًا، دون محرري Unity وUnreal أو Roblox Studio. هذه نتائج حكمت عليها نماذج، وليست دليلًا مستقلًا على ألعاب أفضل.

## جرّبه

يدعم تنسيق Agent Skills المفتوح Codex وClaude Code وCursor ووكلاء آخرين متوافقين. عاين التثبيت باستخدام `--list` وافحص تعليمات الجهات الخارجية وثبّت المهارات ذات الصلة فقط إن أمكن.

```bash
npx skills add gamedev-skills/awesome-gamedev-agent-skills
```

قارن الميزة نفسها بالمهارات وبدونها، وقس عمليات البناء العاملة والأخطاء الارتدادية والعمل اليدوي لإصلاحها. ثم دع لاعبين حقيقيين يجربونها. قد تساعد المهارات الوكلاء في بناء الألعاب بطريقة صحيحة، لكنها لا تثبت أن الألعاب تستحق اللعب.
