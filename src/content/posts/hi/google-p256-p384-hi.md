---
title: "Google P-256 छोड़कर P-384 क्यों रख रहा है?"
description: "ठोस सुरक्षा नीति एलिप्टिक कर्व क्रिप्टोग्राफी के अंत की अफवाह से बेहतर साक्ष्य देती है।"
lang: hi
slug: google-p256-p384-hi
translationKey: google-p256-p384-2026
pubDatetime: 2026-12-05T00:00:00+07:00
draft: false
featured: false
tags: [technology]
---

4 दिसंबर 2026 को Martin Shkreli ने अपने Godel Terminal की खबरें साझा कीं। उनमें P-256 के व्यावहारिक रूप से टूटने का दावा और एक अनाम तकनीकी CEO का अनुमान था कि एलिप्टिक कर्व जल्द आसानी से तोड़े जा सकेंगे। [OfficeChai ने 5 दिसंबर को P-256 और P = BQP के दावों की खबर दी][rumor]। CEO का अनुमान Shkreli की पोस्ट के स्क्रीनशॉट में है; मूल पोस्ट और उसके स्रोत की स्वतंत्र पुष्टि नहीं हो सकी। [अमेरिकी सरकार के पहले के बयान][nsa] ने मौजूदा क्रिप्टोग्राफी को प्रभावित करने वाली खोजों की पुष्टि की, अफवाह वाले हमले या गणितीय प्रमाण की नहीं।

## Google वास्तव में क्या बदल रहा है?

3 दिसंबर को [Chrome सुरक्षा टीम][chrome] ने घोषणा की कि वह 15 मार्च 2027 से P-256 वाली प्रमाणपत्र प्राधिकरण (CA) कुंजियों पर भरोसा बंद करना चाहती है। यह नीति की समयसीमा है, हमले की अनुमानित तारीख नहीं। [Google Trust Services][gts] ने P-384 या अधिक मजबूत मध्यवर्ती कुंजियां लगाने तक ECDSA प्रमाणपत्र जारी करना रोकने की योजना बनाई; RSA जारी करने में तत्काल बदलाव की घोषणा नहीं की।

P-384 भी एलिप्टिक कर्व है। प्रचलित क्लासिकल हमलों के आधार पर [NIST के अनुमान][nist] P-256 को 128 बिट और P-384 को 192 बिट सुरक्षा देते हैं। अनुमानित गणना में लगभग 2^64 गुना अंतर है। नया एल्गोरिदम यह अनुपात पूरी तरह बदल सकता है। बड़ी कर्व को अस्थायी विकल्प रखना छोटी कर्व की चिंता से मेल खाता है; इससे न सभी छोटी कर्व टूटना सिद्ध होता है, न बड़ी कर्व की स्थायी सुरक्षा।

## कौन-सा प्रमाण आकलन बदलेगा?

यदि P = BQP सिद्ध हो, तो [Shor के परिणाम][shor] के आधार पर पूर्णांक गुणनखंड और डिस्क्रीट लॉगरिदम जैसी समस्याओं के क्लासिकल बहुपद-समय एल्गोरिदम संभव होंगे। बहुपद समय का मतलब उपयोगी गति नहीं। कोई सार्वजनिक प्रमाण नहीं मिला।

[बिटकॉइन][btc] और सामान्य [एथेरियम लेनदेन][eth] secp256k1 इस्तेमाल करते हैं, P-256 नहीं। केवल P-256 पर लागू हमला उन्हें बचा सकता है। समान आकार की कर्व पर डिस्क्रीट लॉगरिदम का सामान्य हमला स्वामित्व को खतरे में डाल सकता है, खासकर जहां सार्वजनिक कुंजी उजागर है। प्रमाणपत्र प्राधिकरण कुंजी का प्रकार बदल सकते हैं; ब्लॉकचेन को सहमति, वॉलेट समर्थन और मौजूदा धारकों की कार्रवाई भी चाहिए।

सबसे महत्वपूर्ण अनुपलब्ध साक्ष्य है कि कौन-सी कर्व प्रभावित हैं और गणना की लागत क्या है। तब तक जांचे हुए क्रिप्टोग्राफिक विकल्पों की ओर तेजी से बढ़ें, लेकिन समयसीमा, अनाम दावे या नीति परिवर्तन को सिद्ध हमला न मानें।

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
