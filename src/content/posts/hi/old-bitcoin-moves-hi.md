---
title: "जब 800 पुराने बिटकॉइन चले, तो हम वास्तव में क्या जानते हैं?"
description: "AI की क्रिप्टोग्राफी चेतावनी, निष्क्रिय बिटकॉइन और वैध हस्ताक्षर व स्वामित्व का अंतर।"
lang: hi
slug: old-bitcoin-moves-hi
translationKey: old-bitcoin-moves-2026
pubDatetime: 2026-12-04T08:00:00+07:00
draft: false
featured: false
tags: [technology]
---

3 दिसंबर 2026 को [Galaxy Research (@glxyresearch)][g] की पोस्ट के स्क्रीनशॉट के अनुसार दिसंबर 2009 और जनवरी 2010 के 50-50 BTC वाले 16 माइनिंग पुरस्कार पहली बार स्थानांतरित हुए: कुल 800 BTC, बताई गई कीमत पर करीब 4.7 करोड़ डॉलर। वे लगभग सत्रह साल से निष्क्रिय थे। आंकड़े स्क्रीनशॉट से हैं; मूल थ्रेड नहीं खुला और लेनदेन की स्वतंत्र जांच नहीं हुई। [Crypto.news][c] और [Decrypt][d] ने भी Galaxy के विश्लेषण का हवाला देते हुए इन लेनदेन की खबर दी।

## चेतावनी वास्तविक है, क्रिप्टोग्राफी टूटना प्रमाणित नहीं

2 दिसंबर को [ONCD, NSA और CISA][n] ने पुष्टि की कि AI की मदद से हुई खोजें मौजूदा क्रिप्टोग्राफी को प्रभावित करती हैं, लेकिन तत्काल व्यापक खतरे की पुष्टि नहीं की। [आठ प्रौद्योगिकी कंपनियों][o] ने पोस्ट-क्वांटम मानकों पर तेजी से जाने का समर्थन किया।

उसी दिन [क्रिप्टोग्राफर Filippo Valsorda][v] ने 256-बिट एलिप्टिक कर्व में कमजोरी की आशंका जताई। यह व्याख्या है, सार्वजनिक रूप से बताया गया हमला नहीं। [अप्रैल 2022 का RFC 9151][r] बताता है कि कुछ मजबूत पैरामीटर पहले से पसंद किए जाते थे।

## स्वामित्व क्यों खतरे में है

बिटकॉइन के [ECDSA और Schnorr हस्ताक्षर][b] secp256k1 पर आधारित हैं। यदि इस कर्व पर सार्वजनिक कुंजी से निजी कुंजी निकालना व्यावहारिक हो जाए, तो खुली सार्वजनिक कुंजियां जोखिम बन जाएंगी। एथेरियम में भी खाता हस्ताक्षरों का जोखिम है; संबंधित कर्व प्रभावित हों तो वैलिडेटर हस्ताक्षर और कुछ प्रमाण भी खतरे में पड़ सकते हैं। माइनिंग और आपूर्ति सीमा अपने-आप नहीं टूटेंगी।

बिटकॉइन का [BIP 360][p] अभी मसौदा है, पूर्ण पोस्ट-क्वांटम सुरक्षा नहीं। 23 नवंबर को [एथेरियम फाउंडेशन के Kev Wedderburn][e] ने हैश आधारित हस्ताक्षरों और कमिटमेंट की योजना बताई।

## लेनदेन से क्या पता नहीं चलता

चेतावनी के बाद मालिक अपनी संपत्ति रखने का तरीका बदल सकता है। एक और संभावित कारण है: मई में [Galaxy के Alex Thorn][t] ने न्यूयॉर्क के उस मुकदमे का विवरण दिया जिसमें 39,069 निष्क्रिय पतों पर स्वामित्व मांगा गया था। इन 16 पुरस्कारों के उसमें शामिल होने की पुष्टि यहां नहीं हुई। दोनों खबरों के अनुसार सभी सोलह स्रोत पते मुकदमे में शामिल थे। साझा माइनिंग इतिहास और नए P2WSH पतों पर स्थानांतरण समन्वित कस्टडी बदलाव के अनुरूप हैं, लेकिन उसका प्रमाण नहीं।

वैध लेनदेन यह नहीं बताता कि हस्ताक्षर करने वाला मूल मालिक है, चोर है या सरकार। किसी राज्य की गुप्त क्षमता संभव है, लेकिन यहां सरकारी हस्तक्षेप का प्रमाण नहीं है।

स्वतंत्र कुंजी-पुनर्प्राप्ति प्रदर्शन या असंबंधित मालिकों के पुष्टि किए गए अनधिकृत लेनदेन आकलन बदल देंगे। तब तक चेतावनी गंभीरता से लें, संयोग को प्रमाण न मानें। व्यावहारिक हमले से पहले बदलाव जरूरी है; उसके बाद एक ही हस्ताक्षर मालिक या हमलावर, किसी का भी हो सकता है।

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
