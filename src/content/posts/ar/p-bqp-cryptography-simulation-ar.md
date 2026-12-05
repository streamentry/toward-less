---
title: "إذا كان P = BQP، فما الذي سينكسر فعلاً؟"
description: "شائعة رياضية وتحذير أمني حقيقي واستنتاج غير مبرر عن المحاكاة."
lang: ar
slug: p-bqp-cryptography-simulation-ar
translationKey: p-bqp-cryptography-simulation-2026
pubDatetime: 2026-12-05T07:20:00+07:00
draft: false
featured: false
tags: [technology]
---

في 4 ديسمبر 2026، اقترح إيلون ماسك أن الحواسيب الكمية لن تتفوق على التقليدية إذا كنا نعيش في محاكاة. جاء رده في نقاش عن شائعة غير مؤكدة مفادها أن معهد MIT أثبت P = BQP. تعذر فتح المنشور الأصلي على X أثناء التحقق، لكن الرد ظهر في نسخة مرآة عامة.

## ما ثبت

في 2 ديسمبر، أعلنت ONCD وNSA وCISA أن شركات ذكاء اصطناعي متقدمة كشفت عن نتائج تؤثر في بعض أنظمة التشفير الحالية. ووفق تقييمها، لم تشكل النتائج بعد تهديدًا فوريًا واسع النطاق. كما دعت NSA أنظمة الأمن القومي إلى تسريع الانتقال إلى التشفير ما بعد الكمي. لم يؤكد أي إعلان إثبات P = BQP أو كسر RSA أو ECC. وحتى 5 ديسمبر، لم يُعثر على برهان علني للمساواة المزعومة.

## معنى المساواة

تضم P مسائل القرار التي تُحل بحساب كلاسيكي حتمي في زمن متعدد الحدود، بينما تسمح BQP بحساب كمي محدود الخطأ. إذا تحققت المساواة، فستوجد خوارزميات كلاسيكية متعددة الحدود لتحليل الأعداد إلى عواملها وحساب اللوغاريتمات المتقطعة عبر صيغ القرار للمسائل التي درسها شور عام 1995. ستنهار تقاربيًا افتراضات الصعوبة وراء RSA وتشفير المنحنيات الإهليلجية وديفي-هيلمان التقليدي. لكن الزمن متعدد الحدود ليس بالضرورة عمليًا؛ فقد تكون n^100 خطوة عديمة الجدوى عند أحجام المفاتيح الفعلية.

لا تستلزم المساواة P = NP، ولا تكسر AES أو أنظمة ما بعد الكم القائمة على الشبكات الرياضية تلقائيًا، ولا تثبت إمكان محاكاة جميع مهام أخذ العينات الكمية بكفاءة كلاسيكية. إنها تضعف حجة التفوق الكمي في مسائل القرار، لا كل استخدام للعتاد الكمي.

## المحاكاة ليست تفسيرًا

قد يحاكي حاسوب كلاسيكي خارجي كونًا كميًا بتكلفة هائلة، مع بقاء الحواسيب الكمية داخله أسرع من التقليدية داخله. وقد يكون المحاكي الخارجي كميًا أو يخضع لفيزياء مختلفة. يتطلب حدس ماسك افتراضات إضافية عن موارد المحاكي وعلاقتها بحساباتنا.

لا المساواة ولا نفيها يحسمان ما إذا كنا نعيش في محاكاة.

## الأثر العملي

قد يكتشف الذكاء الاصطناعي خوارزمية كلاسيكية أسرع لتحليل التشفير دون حل مسائل التعقيد هذه أو انتظار حاسوب كمي كبير. وهذا يجعل الانتقال أكثر إلحاحًا، لا مبررًا للذعر. احصر اعتماديات التشفير، واحمِ الأسرار طويلة الأجل، وخطط للترقية وفق معايير مقيمة مثل ML-KEM وML-DSA وSLH-DSA من NIST. لا تضمن هذه مقاومة كل اكتشاف مستقبلي. تصرف بناءً على التحذير المؤكد، وعلّق الحكم على الشائعة.

---

- [Elon Musk (@elonmusk), X reply on simulation and quantum computing, 4 December 2026, status 2128761109532287270](https://x.com/elonmusk/status/2128761109532287270) ([mirror](https://nitter.cf/elonmusk/with_replies)).
- [PQprobe, AI Cryptography Rumors: The Response Is Rotation Either Way, 28 November 2026](https://pqprobe.com/blog/ai-cryptography-rumors-rotation).
- [ONCD, NSA and CISA, Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities, 2 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/).
- [NSA, Immediate Transition to Post-Quantum Cryptography, 2 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/).
- [Peter W. Shor, Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer, 1995](https://arxiv.org/abs/quant-ph/9508027).
- [NIST, Approval of Three Post-Quantum Cryptography Standards, 13 August 2024](https://csrc.nist.gov/news/2024/postquantum-cryptography-fips-approved).
