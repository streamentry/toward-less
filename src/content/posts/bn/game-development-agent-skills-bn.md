---
title: "এআই কোডিং এজেন্টের জন্য গেম তৈরির নির্দেশিকা"
description: "৭৯টি ওপেন-সোর্স গেম ডেভেলপমেন্ট স্কিল ও রাউটারের মূল্যায়নের প্রমাণ।"
lang: bn
slug: game-development-agent-skills-bn
translationKey: awesome-gamedev-agent-skills-2026
pubDatetime: 2026-12-06T11:30:00+07:00
draft: false
featured: false
tags: [technology]
---

এআই কোডিং এজেন্ট গেমের কোড লিখতে পারে। ভালো গেমের জন্য ইঞ্জিনের জ্ঞান, নকশার বিচারবোধ, সামঞ্জস্যপূর্ণ শিল্প ও পরীক্ষা দরকার।

Abhishek Barali-র তৈরি [Awesome GameDev Agent Skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) Apache-2.0 লাইসেন্সে ৭৯টি বিশেষ স্কিল ও ১২টি ইঞ্জিনের জন্য রাউটার দেয়: Godot, Unity, Unreal, Ebitengine, Phaser, PixiJS, three.js, Bevy, pygame, LÖVE, Defold এবং Roblox।

এতে পদার্থবিদ্যা, প্রক্রিয়াভিত্তিক কনটেন্ট তৈরি, সেভ, লেভেল ডিজাইন, নিয়ন্ত্রণের অনুভূতি, UI, পাজল, RPG ও Steam বা itch.io-তে প্রকাশ অন্তর্ভুক্ত। [শিল্পসম্পদ তৈরির প্রক্রিয়া](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/create-game-assets/SKILL.md) দৃশ্যগত লক্ষ্য, সামঞ্জস্যপূর্ণ সম্পদের দল, প্রযুক্তিগত পরীক্ষা, লাইসেন্সের নথি ও চলমান গেমে পরিদর্শন নির্ধারণ করে।

## প্রাসঙ্গিক জ্ঞান নির্বাচন

[রাউটার](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/router/SKILL.md) প্রকল্পের ফাইল থেকে ইঞ্জিন চেনে, নির্ধারিত সংস্করণ যাচাই করে ও কাজের নির্দেশিকা বেছে নেয়। Godot-এ ডাবল জাম্পের জন্য পুরো সংগ্রহের বদলে `godot-2d-movement` ও `platformer` একসঙ্গে ব্যবহার করা যায়।

## প্রমাণ ও সীমাবদ্ধতা

[১১ নভেম্বর ২০২৬-এর মূল্যায়ন](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/evals/RESULTS.md) অনুযায়ী ৩৬৬টি প্রম্পটের মধ্যে স্কিল সক্রিয় করার কথা এমন ২৩৭টিতে Claude Opus 5.5 সঠিক নির্বাচন করেছে ৯৮.৭%; বহু স্কিলের উপদলে হার ৮০%। রক্ষণাবেক্ষণকারীরা জানান ১২টির মধ্যে ১০টি ইঞ্জিনের টুলচেইনে কোডের উদাহরণ পরীক্ষা করা হয়েছে, তবে Unity ও Unreal সম্পাদক বা Roblox Studio নয়। মডেলের বিচার করা এসব ফল উন্নত গেমের স্বাধীন প্রমাণ নয়।

## চেষ্টা করুন

খোলা Agent Skills ফরম্যাট Codex, Claude Code, Cursor ও অন্য সামঞ্জস্যপূর্ণ এজেন্ট সমর্থন করে। `--list` দিয়ে ইনস্টলেশনের তালিকা দেখুন, তৃতীয় পক্ষের নির্দেশ পরীক্ষা করুন এবং সম্ভব হলে শুধু প্রাসঙ্গিক স্কিল ইনস্টল করুন।

```bash
npx skills add gamedev-skills/awesome-gamedev-agent-skills
```

একই ফিচার স্কিলসহ ও ছাড়া তৈরি করে কার্যকর বিল্ড, রিগ্রেশন ও হাতে সংশোধনের পরিমাণ মাপুন। এরপর বাস্তব খেলোয়াড়দের চেষ্টা করতে দিন। স্কিল সঠিকভাবে গেম তৈরিতে সাহায্য করতে পারে, কিন্তু গেমটি খেলার যোগ্য কি না তা প্রমাণ করে না।
