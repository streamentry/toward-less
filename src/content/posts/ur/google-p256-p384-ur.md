---
title: "گوگل P-256 چھوڑ کر P-384 کیوں برقرار رکھ رہا ہے؟"
description: "ٹھوس حفاظتی پالیسی بیضوی منحنیات کی رمزنگاری ختم ہونے کی افواہ سے بہتر ثبوت فراہم کرتی ہے۔"
lang: ur
slug: google-p256-p384-ur
translationKey: google-p256-p384-2026
pubDatetime: 2026-12-05T00:00:00+07:00
draft: false
featured: false
tags: [technology]
---

4 دسمبر 2026 کو Martin Shkreli نے اپنے Godel Terminal کے دعوے نشر کیے: P-256 کو عملی طور پر توڑنے کا دعویٰ اور ایک نامعلوم ٹیکنالوجی کمپنی کے سربراہ کی پیش گوئی کہ بیضوی منحنیات کو توڑنا جلد آسان ہو جائے گا۔ [OfficeChai نے 5 دسمبر کو P-256 اور P = BQP کے دعووں کی خبر دی][rumor]۔ سربراہ کی پیش گوئی Shkreli کی پوسٹ کے اسکرین شاٹ میں موجود ہے؛ اصل پوسٹ اور اس کے ذریعے کی آزادانہ تصدیق نہیں ہو سکی۔ [امریکی حکومت کے پہلے بیان][nsa] نے موجودہ رمزنگاری پر اثر ڈالنے والی دریافتوں کی تصدیق کی، افواہ میں مذکور حملے یا ریاضیاتی ثبوت کی نہیں۔

## گوگل حقیقتاً کیا بدل رہا ہے؟

3 دسمبر کو [Chrome کی سکیورٹی ٹیم][chrome] نے اعلان کیا کہ وہ 15 مارچ 2027 سے P-256 استعمال کرنے والے سرٹیفکیٹ جاری کرنے کے اداروں (CA) کی کلیدوں پر اعتماد ختم کرنا چاہتی ہے۔ یہ پالیسی کی آخری تاریخ ہے، حملے کی پیش گوئی نہیں۔ [Google Trust Services][gts] نے P-384 یا اس سے مضبوط درمیانی کلیدیں نصب ہونے تک ECDSA سرٹیفکیٹ جاری کرنا روکنے کا منصوبہ بنایا؛ RSA جاری کرنے میں فوری تبدیلی کا اعلان نہیں کیا۔

P-384 بھی بیضوی منحنی ہے۔ روایتی کلاسیکی حملوں کے تحت [NIST کے اندازے][nist] P-256 کی حفاظتی قوت 128 بٹ اور P-384 کی 192 بٹ بتاتے ہیں۔ اندازاً حسابی کام میں 2^64 گنا فرق ہے۔ نیا الگورتھم اس تناسب کو مکمل طور پر بدل سکتا ہے۔ بڑی منحنی کو عارضی طور پر رکھنا چھوٹی منحنیات پر تشویش کے مطابق ہے، مگر یہ نہ سب چھوٹی منحنیات کے ٹوٹنے کا ثبوت ہے نہ بڑی منحنیات کی دائمی حفاظت کا۔

## کون سا ثبوت جائزہ بدل دے گا؟

اگر P = BQP ثابت ہو جائے تو [Shor کے نتیجے][shor] کی بنیاد پر تجزیہ بہ عوامل اور مجرد لوگارتھم جیسے مسائل کے لیے کلاسیکی کثیر رقمی وقت کے الگورتھم موجود ہوں گے۔ کثیر رقمی وقت لازماً عملی رفتار نہیں۔ کوئی عوامی ثبوت نہیں ملا۔

[بٹ کوائن][btc] اور عام [ایتھیریم لین دین][eth] P-256 نہیں بلکہ secp256k1 استعمال کرتے ہیں۔ صرف P-256 پر حملہ شاید انہیں متاثر نہ کرے۔ اسی حجم کی منحنیات پر مجرد لوگارتھم کا عمومی حملہ ملکیت کو خطرے میں ڈال سکتا ہے، خاص طور پر جب عوامی کلیدیں ظاہر ہوں۔ سرٹیفکیٹ ادارے کلید کی قسم بدل سکتے ہیں؛ بلاک چین کی منتقلی کے لیے اتفاق رائے، والٹس کی معاونت اور موجودہ مالکان کی کارروائی بھی ضروری ہے۔

سب سے اہم غیر موجود ثبوت متاثرہ منحنیات اور حسابی لاگت کی قابل اعتماد تفصیل ہے۔ تب تک جانچی ہوئی رمزنگاری کی طرف منتقلی تیز کریں، مگر آخری تاریخ، نامعلوم دعوے یا پالیسی کی تبدیلی کو ثابت شدہ حملہ نہ سمجھیں۔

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
