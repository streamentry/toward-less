---
title: "حين تتحرك 800 بيتكوين قديمة، ماذا نعرف حقًا؟"
description: "تحذير تشفيري متعلق بالذكاء الاصطناعي، وبيتكوين خاملة، والفرق بين التوقيع الصحيح والملكية المشروعة."
lang: ar
slug: old-bitcoin-moves-ar
translationKey: old-bitcoin-moves-2026
pubDatetime: 2026-12-04T08:00:00+07:00
draft: false
featured: false
tags: [technology]
---

بحسب لقطة شاشة لمنشور [Galaxy Research ‏(@glxyresearch)][g] في 3 ديسمبر 2026، تحركت للمرة الأولى 16 مكافأة تعدين تعود إلى ديسمبر 2009 ويناير 2010، قيمة كل منها 50 BTC: أي 800 BTC بقيمة تقارب 47 مليون دولار وفق السعر المذكور. ظلت خاملة قرابة سبعة عشر عامًا. الأرقام من لقطة الشاشة؛ تعذر الوصول إلى سلسلة المنشورات الأصلية ولم تُعَد دراسة المعاملات بصورة مستقلة. ونقل كل من [Crypto.news][c] و[Decrypt][d] خبر التحويلات استنادًا إلى تحليل Galaxy.

## تحذير حقيقي، وكسر غير مثبت

في 2 ديسمبر، أكدت [ONCD وNSA وCISA][n] اكتشافات بمساعدة الذكاء الاصطناعي تؤثر في التشفير المستخدم، لكنها لم تعتبرها تهديدًا فوريًا واسع النطاق. وأيدت [ثماني شركات تقنية][o] تسريع الانتقال إلى معايير ما بعد الكم.

في اليوم نفسه، رجّح عالم التشفير [Filippo Valsorda][v] وجود ضعف في المنحنيات الإهليلجية ذات 256 بت. هذا تفسير وليس هجومًا معلنًا. وتبين وثيقة [RFC 9151 الصادرة في أبريل 2022][r] أن بعض المعاملات الأقوى كانت مفضلة منذ سنوات.

## لماذا تصبح الملكية عرضة للخطر؟

تستخدم بيتكوين المنحنى secp256k1 في [توقيعات ECDSA وSchnorr][b]. إذا صار استخراج المفتاح الخاص على هذا المنحنى عمليًا، أصبحت المفاتيح العامة المكشوفة مصدر خطر. وتواجه إيثريوم خطر توقيعات الحسابات أيضًا؛ وإذا تأثرت منحنيات ذات صلة فقد تتعرض توقيعات المدققين وبعض البراهين للخطر. أما التعدين وحدود المعروض فلا تنهار تلقائيًا.

لا يزال [BIP 360 الخاص ببيتكوين][p] مسودة، وليس حماية كاملة لما بعد الكم. وفي 23 نوفمبر عرض [Kev Wedderburn من مؤسسة إيثريوم][e] خططًا لتوقيعات والتزامات قائمة على دوال التجزئة.

## ما لا تكشفه الحركة

قد يكون المالك قد غيّر طريقة حفظ أمواله استجابة للتحذير. وثمة دافع محتمل آخر: في مايو وثّق [Alex Thorn من Galaxy][t] دعوى في نيويورك تطالب بملكية 39,069 عنوانًا خاملًا. لم نتحقق هنا من شمولها هذه المكافآت الست عشرة. ويذكر التقريران أن عناوين المصدر الستة عشر وردت جميعها في الدعوى. ويتسق تاريخ التعدين المشترك والتحويل إلى عناوين P2WSH جديدة مع انتقال منسق للحفظ، دون أن يثبتاه.

لا تكشف المعاملة الصحيحة هل الموقّع مالك أصلي أم سارق أم حكومة. يمكن تصور امتلاك دولة لقدرة سرية، لكن لا دليل هنا على تدخل حكومي.

من شأن عرض مستقل لاستخراج المفاتيح أو معاملات غير مصرح بها مؤكدة لمالكين لا صلة بينهم أن يغير التقييم. حتى ذلك الحين، يجب أخذ التحذير بجدية دون اعتبار المصادفة دليلًا. ينبغي أن يسبق الانتقال أي كسر عملي؛ فبعده قد يمثل التوقيع نفسه المالك أو المهاجم.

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
