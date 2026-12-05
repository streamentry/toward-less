---
title: "Google P-256 सोडून P-384 का ठेवत आहे?"
description: "एलिप्टिक कर्व्ह क्रिप्टोग्राफी संपल्याच्या अफवेपेक्षा ठोस सुरक्षा धोरण अधिक उपयुक्त पुरावा ठरतो."
lang: mr
slug: google-p256-p384-mr
translationKey: google-p256-p384-2026
pubDatetime: 2026-12-05T00:00:00+07:00
draft: false
featured: false
tags: [technology]
---

४ डिसेंबर २०२६ रोजी Martin Shkreli यांनी त्यांच्या Godel Terminal मधील दावे प्रसारित केले: P-256 व्यवहार्य पातळीवर भेदले गेल्याचा दावा आणि एका अनामिक तंत्रज्ञान कंपनीच्या प्रमुखाचे भाकीत की एलिप्टिक कर्व्ह लवकरच सहज भेदता येतील. [OfficeChai ने ५ डिसेंबरला P-256 व P = BQP या दाव्यांबद्दल वृत्त दिले][rumor]. प्रमुखाचे भाकीत Shkreli यांच्या पोस्टच्या स्क्रीनशॉटमध्ये दिसते; मूळ पोस्ट आणि स्रोताची स्वतंत्र पडताळणी होऊ शकली नाही. [अमेरिकन सरकारच्या आधीच्या निवेदनाने][nsa] विद्यमान क्रिप्टोग्राफीवर परिणाम करणाऱ्या शोधांची पुष्टी केली आहे, अफवेतील हल्ल्याची किंवा गणिती सिद्धतेची नाही.

## Google नेमके काय बदलत आहे?

३ डिसेंबरला [Chrome सुरक्षा पथकाने][chrome] १५ मार्च २०२७ पासून P-256 वापरणाऱ्या प्रमाणपत्र प्राधिकरणांच्या (CA) किल्ल्यांवर विश्वास ठेवणे बंद करण्याचा मानस जाहीर केला. ही धोरणाची अंतिम तारीख आहे, हल्ल्याचे भाकीत नाही. [Google Trust Services][gts] P-384 किंवा त्याहून मजबूत मध्यस्थ किल्ल्या वापरात येईपर्यंत ECDSA प्रमाणपत्रे देणे थांबवणार आहे; RSA प्रमाणपत्रांमध्ये तातडीच्या बदलाची घोषणा केलेली नाही.

P-384 हाही एलिप्टिक कर्व्ह आहे. प्रचलित क्लासिकल हल्ल्यांनुसार [NIST च्या अंदाजात][nist] P-256 ची सुरक्षा १२८ बिट आणि P-384 ची १९२ बिट आहे. अंदाजित गणनात्मक कामात सुमारे 2^64 पट फरक आहे. नवीन अल्गोरिदम हे प्रमाण पूर्णपणे बदलू शकतो. मोठा कर्व्ह संक्रमणकाळात ठेवणे लहान कर्व्हबद्दलच्या चिंतेशी सुसंगत आहे; यावरून सर्व लहान कर्व्ह भेदले गेले किंवा मोठे कर्व्ह कायम सुरक्षित आहेत हे सिद्ध होत नाही.

## कोणता पुरावा मूल्यांकन बदलेल?

P = BQP सिद्ध झाल्यास [Shor यांच्या निष्कर्षानुसार][shor] अवयव पाडणे आणि डिस्क्रीट लॉगरिदम यांसारख्या समस्यांसाठी क्लासिकल बहुपदीय वेळेचे अल्गोरिदम अस्तित्वात असतील. बहुपदीय वेळ म्हणजे व्यवहार्य वेग नव्हे. कोणतीही सार्वजनिक सिद्धता सापडलेली नाही.

[बिटकॉइन][btc] आणि सामान्य [इथेरियम व्यवहार][eth] P-256 ऐवजी secp256k1 वापरतात. P-256 पुरता विशिष्ट हल्ला त्यांच्यावर परिणाम करेलच असे नाही. समान आकाराच्या कर्व्हवरील डिस्क्रीट लॉगरिदमचा सर्वसाधारण हल्ला मालकीला धोका निर्माण करू शकतो, विशेषतः सार्वजनिक किल्ल्या उघड झाल्यास. CA किल्ल्यांचा प्रकार बदलू शकतात; ब्लॉकचेनच्या संक्रमणासाठी एकमत, वॉलेटचा आधार आणि सध्याच्या धारकांची कृतीही आवश्यक आहे.

नेमके कोणते कर्व्ह प्रभावित झाले आणि गणनेचा खर्च किती आहे, याची विश्वासार्ह माहिती हा सर्वांत महत्त्वाचा अपुरा पुरावा आहे. तोपर्यंत मूल्यांकन केलेल्या क्रिप्टोग्राफिक पर्यायांकडे संक्रमण वेगाने करा; अंतिम तारीख, अनामिक दावा किंवा धोरणातील बदल यांना सिद्ध हल्ला समजू नका.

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
