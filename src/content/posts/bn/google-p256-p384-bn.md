---
title: "Google কেন P-256 বাদ দিয়ে P-384 রাখছে?"
description: "উপবৃত্তাকার বক্ররেখার ক্রিপ্টোগ্রাফি ভেঙে পড়ার গুজবের চেয়ে বাস্তব নিরাপত্তানীতি বেশি তথ্য দেয়।"
lang: bn
slug: google-p256-p384-bn
translationKey: google-p256-p384-2026
pubDatetime: 2026-12-05T00:00:00+07:00
draft: false
featured: false
tags: [technology]
---

২০২৬ সালের ৪ ডিসেম্বর Martin Shkreli তাঁর Godel Terminal-এর কিছু দাবি প্রচার করেন: P-256 বাস্তবে ভাঙা গেছে এবং নাম প্রকাশ না করা এক প্রযুক্তি প্রতিষ্ঠানের প্রধানের ধারণা, শিগগিরই উপবৃত্তাকার বক্ররেখা ভাঙা সহজ হবে। [OfficeChai ৫ ডিসেম্বর P-256 ও P = BQP দাবির খবর প্রকাশ করে][rumor]। প্রধানের পূর্বাভাসটি Shkreli-এর পোস্টের স্ক্রিনশটে আছে; মূল পোস্ট ও সূত্র স্বাধীনভাবে যাচাই করা যায়নি। [যুক্তরাষ্ট্র সরকারের আগের বিবৃতি][nsa] বর্তমান ক্রিপ্টোগ্রাফিকে প্রভাবিত করা আবিষ্কার নিশ্চিত করে, গুজবে বলা আক্রমণ বা গাণিতিক প্রমাণ নয়।

## Google আসলে কী বদলাচ্ছে?

৩ ডিসেম্বর [Chrome-এর নিরাপত্তা দল][chrome] জানায়, ২০২৭ সালের ১৫ মার্চ থেকে P-256 ব্যবহারকারী সার্টিফিকেট কর্তৃপক্ষের (CA) কী আর বিশ্বাস না করার পরিকল্পনা রয়েছে। এটি নীতির সময়সীমা, হামলার পূর্বাভাস নয়। [Google Trust Services][gts] P-384 বা আরও শক্তিশালী মধ্যবর্তী কী স্থাপন না হওয়া পর্যন্ত ECDSA সার্টিফিকেট প্রদান স্থগিত রাখার পরিকল্পনা করেছে; RSA প্রদান নিয়ে তাৎক্ষণিক পরিবর্তন ঘোষণা করেনি।

P-384-ও একটি উপবৃত্তাকার বক্ররেখা। প্রচলিত ক্লাসিক্যাল আক্রমণের ক্ষেত্রে [NIST-এর হিসাব][nist] অনুযায়ী P-256-এর নিরাপত্তা ১২৮ বিট এবং P-384-এর ১৯২ বিট। আনুমানিক গণনার পার্থক্য প্রায় 2^64 গুণ। নতুন অ্যালগরিদম এই অনুপাত সম্পূর্ণ বদলে দিতে পারে। বড় বক্ররেখা সাময়িকভাবে রাখা ছোটগুলোর নিরাপত্তা নিয়ে উদ্বেগের সঙ্গে সামঞ্জস্যপূর্ণ; এতে সব ছোট বক্ররেখা ভাঙার বা বড়গুলো চিরকাল নিরাপদ থাকার প্রমাণ মেলে না।

## কী প্রমাণ মূল্যায়ন বদলাবে?

P = BQP প্রমাণিত হলে [Shor-এর ফলাফল][shor] অনুসারে উৎপাদক বিশ্লেষণ ও বিচ্ছিন্ন লগারিদমের মতো সমস্যায় ক্লাসিক্যাল বহুপদী-সময়ের অ্যালগরিদম থাকবে। বহুপদী সময় মানেই ব্যবহারযোগ্য গতি নয়। কোনো প্রকাশ্য প্রমাণ পাওয়া যায়নি।

[বিটকয়েন][btc] ও সাধারণ [ইথেরিয়াম লেনদেন][eth] P-256 নয়, secp256k1 ব্যবহার করে। শুধু P-256-এর আক্রমণ তাদের প্রভাবিত না-ও করতে পারে। সমান আকারের বক্ররেখায় বিচ্ছিন্ন লগারিদমের সাধারণ আক্রমণ মালিকানা বিপন্ন করতে পারে, বিশেষত প্রকাশিত পাবলিক কী থাকলে। CA কী-এর ধরন বদলাতে পারে; ব্লকচেইনের পরিবর্তনে ঐকমত্য, ওয়ালেটের সমর্থন এবং বর্তমান মালিকদের পদক্ষেপও প্রয়োজন।

সবচেয়ে গুরুত্বপূর্ণ অনুপস্থিত প্রমাণ হলো কোন বক্ররেখা আক্রান্ত এবং গণনার খরচ কত, তার নির্ভরযোগ্য বিবরণ। ততদিন যাচাইকৃত ক্রিপ্টোগ্রাফিতে দ্রুত স্থানান্তর করুন, কিন্তু সময়সীমা, নামহীন দাবি বা নীতি পরিবর্তনকে প্রমাণিত আক্রমণ ভাববেন না।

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
