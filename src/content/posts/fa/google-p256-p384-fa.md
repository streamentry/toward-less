---
title: "چرا گوگل P-256 را کنار می‌گذارد اما P-384 را حفظ می‌کند؟"
description: "یک سیاست امنیتی مشخص از شایعهٔ پایان رمزنگاری منحنی‌های بیضوی اطلاعات بیشتری می‌دهد."
lang: fa
slug: google-p256-p384-fa
translationKey: google-p256-p384-2026
pubDatetime: 2026-12-05T00:00:00+07:00
draft: false
featured: false
tags: [technology]
---

در ۴ دسامبر ۲۰۲۶، Martin Shkreli ادعاهایی را از Godel Terminal خود منتشر کرد: شکستن عملی P-256 و پیش‌بینی منتسب به مدیرعامل ناشناس یک شرکت فناوری مبنی بر اینکه به‌زودی شکستن منحنی‌های بیضوی آسان خواهد شد. [OfficeChai در ۵ دسامبر ادعاهای P-256 و P = BQP را گزارش کرد][rumor]. پیش‌بینی مدیرعامل در تصویر پست دیده می‌شود؛ اصل پست و منبع آن مستقلاً تأیید نشد. [بیانیهٔ پیشین دولت آمریکا][nsa] کشف‌هایی مؤثر بر رمزنگاری موجود را تأیید می‌کند، نه حمله یا اثبات ریاضی مطرح‌شده در شایعه.

## گوگل واقعاً چه چیزی را تغییر می‌دهد؟

در ۳ دسامبر [تیم امنیت Chrome][chrome] اعلام کرد قصد دارد از ۱۵ مارس ۲۰۲۷ اعتماد به کلیدهای مراجع صدور گواهی (CA) مبتنی بر P-256 را متوقف کند. این مهلت اجرای سیاست است، نه تاریخ پیش‌بینی‌شدهٔ حمله. [Google Trust Services][gts] قصد دارد صدور گواهی ECDSA را تا استقرار کلیدهای میانی P-384 یا قوی‌تر متوقف کند؛ تغییر فوری در صدور RSA اعلام نشده است.

P-384 نیز منحنی بیضوی است. طبق [برآورد NIST][nist] با فرض حملات کلاسیک شناخته‌شده، قدرت امنیتی P-256 برابر ۱۲۸ بیت و P-384 برابر ۱۹۲ بیت است. تفاوت کار محاسباتی برآوردشده حدود 2^64 برابر است. الگوریتمی تازه ممکن است این نسبت را کاملاً تغییر دهد. حفظ موقت منحنی بزرگ‌تر با نگرانی دربارهٔ منحنی‌های کوچک‌تر سازگار است، اما نه شکستن همهٔ منحنی‌های کوچک را ثابت می‌کند و نه امنیت همیشگی منحنی‌های بزرگ را.

## چه مدرکی ارزیابی را تغییر می‌دهد؟

اگر P = BQP اثبات شود، با توجه به [نتیجهٔ Shor][shor] الگوریتم‌های کلاسیک با زمان چندجمله‌ای برای مسائلی مانند تجزیه به عوامل و لگاریتم گسسته وجود خواهند داشت. زمان چندجمله‌ای لزوماً به معنای سرعت کاربردی نیست. هیچ اثبات عمومی یافت نشد.

[بیت‌کوین][btc] و [تراکنش‌های عادی اتریوم][eth] از secp256k1 استفاده می‌کنند، نه P-256. حمله‌ای مختص P-256 ممکن است آن‌ها را در امان بگذارد. حمله‌ای عمومی به لگاریتم گسسته روی منحنی‌های هم‌اندازه می‌تواند مالکیت را تهدید کند، به‌ویژه اگر کلیدهای عمومی افشا شده باشند. مراجع صدور گواهی می‌توانند نوع کلید را تغییر دهند؛ گذار بلاک‌چین به اجماع، پشتیبانی کیف پول‌ها و اقدام دارندگان فعلی هم نیاز دارد.

مهم‌ترین مدرک غایب، توصیفی قابل اعتماد از منحنی‌های آسیب‌دیده و هزینهٔ محاسباتی حمله است. تا آن زمان، گذار به رمزنگاری ارزیابی‌شده را تسریع کنیم، بدون آنکه مهلت، ادعای ناشناس یا تغییر سیاست را با شکستن اثبات‌شده اشتباه بگیریم.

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
