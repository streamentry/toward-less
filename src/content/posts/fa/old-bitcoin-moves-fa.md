---
title: "وقتی ۸۰۰ بیت‌کوین قدیمی جابه‌جا می‌شوند، واقعاً چه می‌دانیم؟"
description: "هشدار رمزنگاری مرتبط با هوش مصنوعی، بیت‌کوین‌های راکد و تفاوت امضای معتبر با مالکیت مشروع."
lang: fa
slug: old-bitcoin-moves-fa
translationKey: old-bitcoin-moves-2026
pubDatetime: 2026-12-04T08:00:00+07:00
draft: false
featured: false
tags: [technology]
---

بر اساس تصویر یک پست [Galaxy Research (@glxyresearch)][g] در ۳ دسامبر ۲۰۲۶، شانزده پاداش استخراج، هر کدام ۵۰ BTC، متعلق به دسامبر ۲۰۰۹ و ژانویهٔ ۲۰۱۰ برای نخستین بار جابه‌جا شدند: مجموعاً ۸۰۰ BTC به ارزش حدود ۴۷ میلیون دلار با قیمت اعلام‌شده. نزدیک به هفده سال راکد بودند. اعداد از تصویر پست گرفته شده‌اند؛ دسترسی به رشته‌پست اصلی ممکن نبود و تراکنش‌ها مستقلاً بازسازی نشده‌اند. [Crypto.news][c] و [Decrypt][d] نیز با استناد به تحلیل Galaxy این انتقال‌ها را گزارش کردند.

## هشدار واقعی است، شکستن رمزنگاری ثابت نشده است

در ۲ دسامبر، [ONCD، NSA و CISA][n] تأیید کردند که کشف‌هایی با کمک هوش مصنوعی بر رمزنگاری موجود اثر می‌گذارند، اما آن‌ها را تهدیدی فوری و گسترده ندانستند. [هشت شرکت فناوری][o] از تسریع گذار به استانداردهای پساکوانتومی حمایت کردند.

همان روز، رمزنگار [Filippo Valsorda][v] احتمال ضعفی در منحنی‌های بیضوی ۲۵۶ بیتی را مطرح کرد. این یک تفسیر است، نه حمله‌ای که جزئیاتش منتشر شده باشد. [RFC 9151 آوریل ۲۰۲۲][r] نشان می‌دهد برخی پارامترهای قوی‌تر از سال‌ها قبل ترجیح داده می‌شدند.

## چرا مالکیت در خطر است

بیت‌کوین در [امضاهای ECDSA و Schnorr][b] از secp256k1 استفاده می‌کند. اگر بازیابی کلید خصوصی روی این منحنی عملی شود، کلیدهای عمومی افشاشده به عامل خطر تبدیل می‌شوند. اتریوم نیز با همین خطر در امضاهای حساب روبه‌روست؛ اگر منحنی‌های مرتبط آسیب ببینند، امضاهای اعتبارسنج‌ها و برخی اثبات‌ها نیز ممکن است آسیب‌پذیر شوند. استخراج و سقف عرضه خودبه‌خود مختل نمی‌شوند.

[BIP 360 بیت‌کوین][p] هنوز پیش‌نویس است، نه حفاظت کامل پساکوانتومی. در ۲۳ نوامبر، [Kev Wedderburn از بنیاد اتریوم][e] برنامه‌هایی برای امضاها و تعهدات رمزنگاری مبتنی بر هش شرح داد.

## جابه‌جایی چه چیزی را نشان نمی‌دهد

ممکن است مالک در واکنش به هشدار شیوهٔ نگهداری دارایی‌اش را تغییر داده باشد. انگیزهٔ احتمالی دیگری هم وجود دارد: در ماه مه، [Alex Thorn از Galaxy][t] پرونده‌ای قضایی در نیویورک را مستند کرد که مدعی مالکیت ۳۹٬۰۶۹ نشانی راکد بود. در اینجا بررسی نشده که این شانزده پاداش در آن فهرست بوده‌اند یا نه. هر دو گزارش می‌گویند هر شانزده نشانی مبدأ در پروندهٔ قضایی ذکر شده‌اند. سابقهٔ مرتبط استخراج و انتقال به نشانی‌های تازهٔ P2WSH با تغییر هماهنگ شیوهٔ نگهداری سازگار است، اما آن را اثبات نمی‌کند.

تراکنش معتبر مشخص نمی‌کند امضاکننده مالک اولیه است، دزد است یا دولت. توانایی محرمانهٔ یک دولت قابل تصور است؛ اما اینجا مدرکی از دخالت دولت وجود ندارد.

نمایش مستقل بازیابی کلید یا تراکنش‌های غیرمجاز تأییدشده از مالکان نامرتبط ارزیابی را تغییر خواهد داد. تا آن زمان باید هشدار را جدی گرفت، بی‌آنکه هم‌زمانی را مدرک دانست. گذار باید پیش از عملی شدن حمله انجام شود: پس از آن، یک امضا ممکن است نمایندهٔ مالک یا مهاجم باشد.

---

- [Galaxy Research (@glxyresearch), “In the early hours of Dec. 3,” December 3, 2026 (X status 2128485074375238082)][g]
- [ONCD, NSA and CISA, Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities, December 2, 2026][n]
- [OpenAI et al., Joint Statement on Transition to Post-Quantum Cryptography, December 2, 2026][o]
- [Filippo Valsorda, What to Make of the NSA Advisory, December 2, 2026][v]
- [D. Cooley, RFC 9151, April 2022][r]
- [Pieter Wuille, Jonas Nick and Tim Ruffing, BIP 340: Schnorr Signatures for secp256k1, January 19, 2020][b]
- [Hunter Beast, Ethan Heilman and Isabel Foxen Duke, BIP 360: Pay-to-Merkle-Root (P2MR), draft assigned December 18, 2024][p]
- [Kev Wedderburn, PQAI #0: Preparing Ethereum for a Post-Quantum, Post-AI World, November 23, 2026][e]
- [Alex Thorn, ‘Salomon Brothers’ Client Sues to Claim Legal Ownership of Satoshi’s Coins, May 27, 2026][t]
- [Lawrence Mondal, Bitcoin dormancy record falls as $47M in BTC moves after nearly 17 years, Crypto.news, December 3, 2026][c]
- [Jose Antonio Lanz, Satoshi-Era Bitcoin Stirs: Oldest-Ever Dormant Coins Move as Market Panics, Decrypt, December 3, 2026][d]


[g]: https://x.com/glxyresearch/status/2128485074375238082
[n]: https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/
[o]: https://openai.com/index/joint-statement-post-quantum-cryptography/
[v]: https://words.filippo.io/nsa-advisory/
[r]: https://www.rfc-editor.org/rfc/rfc9151.html
[b]: https://bips.dev/340/
[p]: https://bips.dev/360/
[e]: https://blog.ethereum.org/en/2026/11/23/pqai-0
[t]: https://www.galaxy.com/insights/research/satoshi-bitcoin-salomon-brothers-patoshi-abandoned-property-new-york-noah-doe-lawsuit

[c]: https://crypto.news/bitcoin-dormancy-record-800-btc/
[d]: https://decrypt.co/384507/satoshi-era-bitcoin-stirs-oldest-ever-dormant-coins-move
