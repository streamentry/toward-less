---
title: "اگر P = BQP باشد، واقعاً چه چیزی فرو می‌ریزد؟"
description: "یک شایعهٔ ریاضی، یک هشدار امنیتی واقعی و استنتاجی بی‌پشتوانه دربارهٔ شبیه‌سازی."
lang: fa
slug: p-bqp-cryptography-simulation-fa
translationKey: p-bqp-cryptography-simulation-2026
pubDatetime: 2026-12-05T07:20:00+07:00
draft: false
featured: false
tags: [technology]
---

در ۴ دسامبر ۲۰۲۶، ایلان ماسک پیشنهاد کرد که اگر در یک شبیه‌سازی زندگی کنیم، رایانه‌های کوانتومی بر رایانه‌های کلاسیک برتری نخواهند داشت. پاسخ او در بحثی دربارهٔ شایعهٔ تأییدنشدهٔ اثبات P = BQP در MIT مطرح شد. هنگام بررسی، پست اصلی در X قابل دسترسی نبود، اما پاسخ در یک نسخهٔ آینه‌ای عمومی دیده شد.

## آنچه تأیید شده است

در ۲ دسامبر، ONCD، NSA و CISA اعلام کردند شرکت‌های پیشرو هوش مصنوعی یافته‌هایی را گزارش کرده‌اند که بر بخشی از رمزنگاری موجود اثر می‌گذارد. به ارزیابی آن‌ها، این یافته‌ها هنوز تهدیدی فوری و گسترده ایجاد نکرده‌اند. NSA همچنین خواستار تسریع گذار سامانه‌های امنیت ملی به رمزنگاری پساکوانتومی شد. هیچ‌یک از اطلاعیه‌ها اثبات P = BQP یا شکسته شدن RSA یا ECC را تأیید نکرد. تا ۵ دسامبر، مدرک اثبات عمومی برای این برابری پیدا نشد.

## معنای برابری

P مجموعهٔ مسائل تصمیم‌گیری است که با محاسبات کلاسیک قطعی در زمان چندجمله‌ای حل می‌شوند؛ BQP محاسبات کوانتومی با خطای کران‌دار را مجاز می‌داند. اگر P = BQP باشد، از طریق صورت تصمیم‌گیری مسائلی که شور در سال ۱۹۹۵ بررسی کرد، الگوریتم‌های کلاسیک چندجمله‌ای برای تجزیه به عوامل و لگاریتم گسسته وجود خواهند داشت. فرض‌های دشواری RSA، رمزنگاری منحنی بیضوی و دیفی–هلمن متعارف در معنای مجانبی فرو می‌ریزند. اما زمان چندجمله‌ای لزوماً عملی نیست: n^100 گام ممکن است در اندازه‌های واقعی کلید بی‌فایده باشد.

این برابری مستلزم P = NP نیست، AES یا طرح‌های پساکوانتومی مبتنی بر شبکه‌های ریاضی را خودبه‌خود نمی‌شکند و ثابت نمی‌کند همهٔ مسائل نمونه‌گیری کوانتومی به‌طور کارآمد به روش کلاسیک شبیه‌سازی‌پذیرند. استدلالی مهم برای افزایش سرعت کوانتومی در مسائل تصمیم‌گیری تضعیف می‌شود، نه تمام کاربردهای سخت‌افزار کوانتومی.

## شبیه‌سازی توضیح نیست

یک رایانهٔ کلاسیک بیرونی ممکن است با هزینه‌ای هنگفت جهان کوانتومی را شبیه‌سازی کند. رایانه‌های کوانتومی درون آن همچنان می‌توانند از رایانه‌های کلاسیک داخلی سریع‌تر باشند. شبیه‌ساز بیرونی ممکن است خودش کوانتومی باشد یا از فیزیک دیگری پیروی کند. شهود ماسک به فرض‌هایی اضافی دربارهٔ منابع شبیه‌ساز و رابطهٔ آن با محاسبات ما نیاز دارد.

نه P = BQP و نه نقیض آن تعیین می‌کند که در شبیه‌سازی زندگی می‌کنیم یا نه.

## پیامد عملی

هوش مصنوعی ممکن است بدون حل این پرسش‌های پیچیدگی یا انتظار برای یک رایانهٔ کوانتومی بزرگ، الگوریتم کلاسیک سریع‌تری برای تحلیل رمز پیدا کند. این امکان گذار را ضروری‌تر می‌کند، نه اینکه دلیلی برای وحشت باشد. وابستگی‌های رمزنگاری را فهرست کنید، از اسرار بلندمدت محافظت کنید و برای ارتقا بر اساس استانداردهای ارزیابی‌شدهٔ NIST مانند ML-KEM، ML-DSA و SLH-DSA برنامه‌ریزی کنید. آن‌ها در برابر همهٔ کشف‌های آینده تضمین نیستند. بر اساس هشدار تأییدشده اقدام کنید و داوری دربارهٔ شایعه را معلق نگه دارید.

---

- [Elon Musk (@elonmusk), X reply on simulation and quantum computing, 4 December 2026, status 2128761109532287270](https://x.com/elonmusk/status/2128761109532287270) ([mirror](https://nitter.cf/elonmusk/with_replies)).
- [PQprobe, AI Cryptography Rumors: The Response Is Rotation Either Way, 28 November 2026](https://pqprobe.com/blog/ai-cryptography-rumors-rotation).
- [ONCD, NSA and CISA, Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities, 2 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/).
- [NSA, Immediate Transition to Post-Quantum Cryptography, 2 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/).
- [Peter W. Shor, Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer, 1995](https://arxiv.org/abs/quant-ph/9508027).
- [NIST, Approval of Three Post-Quantum Cryptography Standards, 13 August 2024](https://csrc.nist.gov/news/2024/postquantum-cryptography-fips-approved).
