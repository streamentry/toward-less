---
title: "راهنمای توسعهٔ بازی برای عامل برنامه‌نویسی هوش مصنوعی"
description: "۷۹ مهارت متن‌باز توسعهٔ بازی و شواهد ارزیابی مسیریاب."
lang: fa
slug: game-development-agent-skills-fa
translationKey: awesome-gamedev-agent-skills-2026
pubDatetime: 2026-12-06T11:30:00+07:00
draft: false
featured: false
tags: [technology]
---

عامل‌های برنامه‌نویسی هوش مصنوعی می‌توانند کد بازی بنویسند. بازی خوب به شناخت موتور، قضاوت طراحی، هنر هماهنگ و آزمایش نیز نیاز دارد.

[Awesome GameDev Agent Skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) ساختهٔ Abhishek Barali با مجوز Apache-2.0، ۷۹ مهارت تخصصی و یک مسیریاب برای ۱۲ موتور ارائه می‌دهد: Godot، Unity، Unreal، Ebitengine، Phaser، PixiJS، three.js، Bevy، pygame، LÖVE، Defold و Roblox.

فهرست شامل فیزیک، تولید رویه‌ای محتوا، ذخیرهٔ بازی، طراحی مرحله، حس کنترل، رابط کاربری، معما، RPG و انتشار در Steam یا itch.io است. [فرایند تولید هنری](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/create-game-assets/SKILL.md) هدف بصری، مجموعه‌های هماهنگ دارایی، بررسی فنی، ثبت مجوزها و بازبینی در بازی در حال اجرا را تعیین می‌کند.

## انتخاب دانش مرتبط

[مسیریاب](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/router/SKILL.md) موتور را از فایل‌های پروژه شناسایی می‌کند، نسخهٔ تثبیت‌شده را بررسی می‌کند و راهنمای متناسب با کار را برمی‌گزیند. پرش دوبل در Godot می‌تواند به‌جای بارگذاری کل فهرست از ترکیب `godot-2d-movement` و `platformer` استفاده کند.

## شواهد و محدودیت‌ها

[ارزیابی ۱۱ نوامبر ۲۰۲۶](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/evals/RESULTS.md) گزارش می‌دهد Claude Opus 5.5 در ۲۳۷ درخواست از ۳۶۶ درخواست که باید مهارتی را فعال می‌کردند، ۹۸٫۷٪ انتخاب درست داشت؛ زیرمجموعهٔ چندمهارتی ۸۰٪ به دست آورد. نگهدارندگان از آزمایش نمونه‌های کد با ابزارهای ۱۰ موتور از ۱۲ موتور خبر می‌دهند، اما ویرایشگرهای Unity و Unreal و Roblox Studio آزمایش نشدند. نتایج داوری‌شده توسط مدل‌ها شاهد مستقل بازی‌های بهتر نیستند.

## امتحان کنید

قالب باز Agent Skills از Codex، Claude Code، Cursor و سایر عامل‌های سازگار پشتیبانی می‌کند. با `--list` نصب را پیش‌نمایش کنید، دستورهای شخص ثالث را بررسی کنید و در صورت امکان فقط مهارت‌های مرتبط را نصب کنید.

```bash
npx skills add gamedev-skills/awesome-gamedev-agent-skills
```

یک قابلیت یکسان را با مهارت‌ها و بدون آن‌ها مقایسه کنید: بیلدهای قابل اجرا، خطاهای بازگشتی و اصلاح دستی را بسنجید. سپس بگذارید بازیکنان واقعی آن را امتحان کنند. مهارت‌ها می‌توانند به ساخت صحیح بازی کمک کنند، اما ثابت نمی‌کنند بازی ارزش بازی کردن دارد.
