---
title: "P = BQP असेल तर नेमके काय कोसळेल?"
description: "गणिताची अफवा, खरी सुरक्षा सूचना आणि सिम्युलेशनबद्दलचा आधारहीन निष्कर्ष."
lang: mr
slug: p-bqp-cryptography-simulation-mr
translationKey: p-bqp-cryptography-simulation-2026
pubDatetime: 2026-12-05T07:20:00+07:00
draft: false
featured: false
tags: [technology]
---

4 डिसेंबर 2026 रोजी इलॉन मस्क यांनी सुचवले की आपण सिम्युलेशनमध्ये राहत असू तर क्वांटम संगणक पारंपरिक संगणकांपेक्षा सरस ठरणार नाहीत. MIT मध्ये P = BQP सिद्ध झाल्याच्या अपुष्ट अफवेवरील चर्चेला त्यांनी उत्तर दिले. पडताळणीच्या वेळी X वरील मूळ पोस्ट उघडली नाही, परंतु सार्वजनिक मिररमध्ये उत्तर दिसले.

## काय पुष्ट झाले आहे

2 डिसेंबरला ONCD, NSA आणि CISA यांनी सांगितले की प्रगत AI कंपन्यांनी विद्यमान कूटलेखनावर परिणाम करणारे काही शोध उघड केले. त्यांच्या मूल्यमापनानुसार अद्याप तातडीचा व्यापक धोका नव्हता. NSA ने राष्ट्रीय सुरक्षा प्रणालींना उत्तर-क्वांटम कूटलेखनाकडे संक्रमण वेगाने करण्यासही सांगितले. कोणत्याही निवेदनाने P = BQP चा पुरावा किंवा RSA अथवा ECC भेदल्याचे पुष्ट केले नाही. 5 डिसेंबरपर्यंत या समानतेचा सार्वजनिक पुरावा सापडला नाही.

## समानतेचा अर्थ

P हा निर्धारक पारंपरिक गणनेने बहुपदी वेळेत सोडवता येणाऱ्या निर्णय समस्यांचा वर्ग आहे; BQP मध्ये मर्यादित त्रुटीसह क्वांटम गणना मान्य आहे. P = BQP असल्यास Shor यांनी 1995 मध्ये अभ्यासलेल्या समस्यांच्या निर्णय रूपांद्वारे अवयव पाडणे आणि विविक्त लॉगरिदम यांसाठी पारंपरिक बहुपदी वेळेचे अल्गोरिदम अस्तित्वात असतील. RSA, लंबवर्तुळीय-वक्र कूटलेखन आणि पारंपरिक Diffie–Hellman यांच्या कठीणपणाची गृहीतके आसिम्प्टोटिक अर्थाने कोसळतील. पण n^100 पायऱ्याही बहुपदी वेळ आहेत आणि प्रत्यक्ष किल्लीच्या आकारांवर निरुपयोगी ठरू शकतात.

यातून P = NP निष्पन्न होत नाही, AES किंवा जालकाधारित उत्तर-क्वांटम योजना आपोआप भेदल्या जात नाहीत, तसेच सर्व क्वांटम नमुना-निवड कामांचे कार्यक्षम पारंपरिक अनुकरण सिद्ध होत नाही. निर्णय समस्यांतील क्वांटम वेगाच्या मुख्य युक्तिवादाला धक्का बसेल, हार्डवेअरच्या सर्व उपयोगांना नव्हे.

## सिम्युलेशन हे स्पष्टीकरण नाही

बाहेरील पारंपरिक संगणक प्रचंड खर्चात क्वांटम विश्वाचे अनुकरण करू शकतो. त्यातील क्वांटम संगणक तरीही आतील पारंपरिक संगणकांपेक्षा वेगवान असू शकतात. बाह्य सिम्युलेटर स्वतः क्वांटम असू शकतो किंवा वेगळ्या भौतिक नियमांनुसार चालू शकतो. मस्क यांच्या तर्काला त्याची संसाधने आणि आपल्या गणनेशी संबंध याबाबत अतिरिक्त गृहीतके आवश्यक आहेत.

P = BQP किंवा त्याचे नाकारणे, यापैकी काहीही आपण सिम्युलेशनमध्ये आहोत का हे ठरवत नाही.

## व्यावहारिक परिणाम

AI हे गणनात्मक गुंतागुंतीचे प्रश्न न सोडवता किंवा मोठ्या क्वांटम संगणकाची वाट न पाहता जलद पारंपरिक कूटविश्लेषण शोधू शकते. यामुळे संक्रमणाची निकड वाढते, घाबरण्याचे कारण मिळत नाही. कूटलेखन अवलंबित्वांची नोंद करा, दीर्घकालीन गुपिते सुरक्षित ठेवा आणि NIST च्या ML-KEM, ML-DSA, SLH-DSA सारख्या मूल्यमापित मानकांनुसार सुधारणा आखा. ती भविष्यातील प्रत्येक शोधापासून संरक्षणाची हमी नाहीत. पुष्ट सूचनेवर कृती करा; अफवेवरील निर्णय राखून ठेवा.

---

- [Elon Musk (@elonmusk), X reply on simulation and quantum computing, 4 December 2026, status 2128761109532287270](https://x.com/elonmusk/status/2128761109532287270) ([mirror](https://nitter.cf/elonmusk/with_replies)).
- [PQprobe, AI Cryptography Rumors: The Response Is Rotation Either Way, 28 November 2026](https://pqprobe.com/blog/ai-cryptography-rumors-rotation).
- [ONCD, NSA and CISA, Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities, 2 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/).
- [NSA, Immediate Transition to Post-Quantum Cryptography, 2 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/).
- [Peter W. Shor, Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer, 1995](https://arxiv.org/abs/quant-ph/9508027).
- [NIST, Approval of Three Post-Quantum Cryptography Standards, 13 August 2024](https://csrc.nist.gov/news/2024/postquantum-cryptography-fips-approved).
