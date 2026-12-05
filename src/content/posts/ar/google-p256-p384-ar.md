---
title: "لماذا يتخلى غوغل عن P-256 ويحتفظ بـ P-384؟"
description: "السياسة الأمنية الملموسة دليل أقوى من شائعة انهيار تشفير المنحنيات الإهليلجية."
lang: ar
slug: google-p256-p384-ar
translationKey: google-p256-p384-2026
pubDatetime: 2026-12-05T00:00:00+07:00
draft: false
featured: false
tags: [technology]
---

في 4 ديسمبر 2026، نقل Martin Shkreli ادعاءات من منصته Godel Terminal، منها كسر عملي لـ P-256 وتوقع منسوب إلى رئيس شركة تقنية لم يُكشف عن اسمه بأن كسر المنحنيات الإهليلجية سيصبح سهلًا قريبًا. [نشر OfficeChai في 5 ديسمبر تقريرًا عن ادعاءَي P-256 وP = BQP][rumor]. ويظهر توقع الرئيس في لقطة شاشة لمنشور Shkreli؛ تعذر التحقق المستقل من المنشور الأصلي ومصدره. أما [البيان السابق للحكومة الأمريكية][nsa] فيؤكد وجود اكتشافات تؤثر في التشفير الحالي، لا الهجوم أو البرهان الرياضي المتداول.

## ما الذي يغيره غوغل فعليًا؟

في 3 ديسمبر أعلن [فريق أمن Chrome][chrome] عزمه التوقف عن الثقة بمفاتيح جهات إصدار الشهادات (CA) التي تستخدم P-256 اعتبارًا من 15 مارس 2027. هذا موعد لتنفيذ سياسة، وليس موعدًا متوقعًا لهجوم. وتخطط [Google Trust Services][gts] لتعليق إصدار شهادات ECDSA حتى نشر مفاتيح وسيطة من P-384 أو أقوى؛ ولم تعلن تغييرًا فوريًا في إصدار RSA.

إن P-384 منحنى إهليلجي أيضًا. ووفق [تقديرات NIST][nist] في ظل الهجمات التقليدية الكلاسيكية، يوفر P-256 قوة أمنية قدرها 128 بت، وP-384 قوة قدرها 192 بت. أي إن فرق العمل المقدّر يبلغ نحو 2^64 مرة. قد تغير خوارزمية جديدة هذه العلاقة كليًا. الاحتفاظ بالمنحنى الأكبر حلًا انتقاليًا يتسق مع القلق بشأن المنحنيات الأصغر، لكنه لا يثبت كسرها جميعًا ولا يضمن أمان الأكبر إلى الأبد.

## ما الدليل الذي سيغير التقييم؟

لو ثبتت المساواة P = BQP، لأمكن استنتاج وجود خوارزميات كلاسيكية بزمن كثير الحدود لمسائل منها تحليل الأعداد إلى عواملها واللوغاريتمات المتقطعة، استنادًا إلى [نتيجة Shor][shor]. وزمن كثير الحدود لا يعني بالضرورة سرعة عملية. لم يُعثر على برهان علني.

تستخدم [بيتكوين][btc] و[معاملات إيثريوم العادية][eth] المنحنى secp256k1 لا P-256. قد لا يصيبهما هجوم خاص بـ P-256، لكن هجومًا عامًا على اللوغاريتمات المتقطعة في منحنيات مماثلة الحجم قد يهدد الملكية، خصوصًا عندما تكون المفاتيح العامة مكشوفة. تستطيع جهات إصدار الشهادات تغيير نوع مفاتيحها؛ أما ترحيل سلاسل الكتل فيتطلب أيضًا توافقًا ودعم المحافظ وتحرك المالكين الحاليين.

أهم دليل غائب هو تحديد موثوق للمنحنيات المتأثرة والتكلفة الحسابية للهجوم. حتى ذلك الحين، ينبغي تسريع الانتقال المدروس للتشفير دون الخلط بين مهلة سياسية أو ادعاء مجهول المصدر أو تغيير في السياسة وبين كسر مثبت.

---

- [Chrome Security Team, Keeping HTTPS Connections Safe in Chrome, 3 December 2026][chrome]
- [Google Trust Services, December 2026 – Issuing CA Defaults and Cryptographic Updates, 3 December 2026][gts]
- [ONCD, NSA and CISA, Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities, 2 December 2026][nsa]
- [OfficeChai Team, Martin Shkreli Claims OpenAI Has Disclosed A P=BQP Result To US Intelligence, Says P-256 Curve Has A “Practical Break”, 5 December 2026][rumor]
- [Elaine Barker, NIST SP 800-57 Part 1 Rev. 5, Recommendation for Key Management, May 2020][nist]
- [Peter W. Shor, Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer, 1995][shor]
- [Pieter Wuille, Jonas Nick and Tim Ruffing, BIP 340: Schnorr Signatures for secp256k1, 19 January 2020][btc]
- [Ethereum documentation, Transactions][eth]

[chrome]: https://blog.google/security/keeping-https-connections-safe-in-chrome/
[gts]: https://developers.google.com/public-key-infrastructure/updates/december2026-issuing-ca-defaults
[nsa]: https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/
[rumor]: https://officechai.com/ai/martin-shkreli-claims-openai-has-disclosed-a-pbqp-result-to-us-intelligence-says-p-256-curve-has-a-practical-break/
[nist]: https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final
[shor]: https://arxiv.org/abs/quant-ph/9508027
[btc]: https://github.com/bitcoin/bips/blob/master/bip-0340.mediawiki
[eth]: https://ethereum.org/developers/docs/transactions/
