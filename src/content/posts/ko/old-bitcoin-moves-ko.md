---
title: "오래된 비트코인 800개가 움직일 때, 우리는 무엇을 아는가?"
description: "AI 암호 기술 경고, 휴면 비트코인, 그리고 유효한 서명과 정당한 소유권의 차이."
lang: ko
slug: old-bitcoin-moves-ko
translationKey: old-bitcoin-moves-2026
pubDatetime: 2026-12-04T08:00:00+07:00
draft: false
featured: false
tags: [technology]
---

2026년 12월 3일 [Galaxy Research(@glxyresearch)][g] 게시물의 스크린샷에 따르면, 2009년 12월과 2010년 1월의 채굴 보상 16건이 처음으로 이전됐다. 건당 50 BTC, 총 800 BTC로 당시 제시된 가격 기준 약 4,700만 달러다. 거의 17년간 움직이지 않았던 코인이다. 수치는 스크린샷에서 가져왔으며, 원본 스레드는 접근할 수 없었고 거래를 독립적으로 재구성하지 않았다. [Crypto.news][c]와 [Decrypt][d]도 Galaxy의 분석을 인용해 이 거래를 보도했다.

## 경고는 사실이지만 암호 해독은 입증되지 않았다

12월 2일 [ONCD, NSA, CISA][n]는 AI의 도움을 받은 발견이 기존 암호 기술에 영향을 준다고 확인하면서도 즉각적이고 광범위한 위협은 아니라고 평가했다. [기술 기업 8곳][o]은 양자 내성 암호 표준으로의 전환 가속화를 지지했다.

같은 날 암호학자 [Filippo Valsorda][v]는 256비트 타원곡선의 취약성 가능성을 제기했다. 이는 해석이지 공개된 공격이 아니다. [2022년 4월 RFC 9151][r]을 보면 더 강한 일부 매개변수는 이미 수년 전부터 선호됐다.

## 소유권이 위험해지는 이유

비트코인의 [ECDSA 및 Schnorr 서명][b]은 secp256k1을 사용한다. 이 곡선에서 개인 키 복원이 실용화되면 노출된 공개 키가 위험 요소가 된다. 이더리움 역시 계정 서명 위험을 공유한다. 관련 곡선에 영향이 있다면 검증자 서명과 일부 증명도 취약해질 수 있다. 채굴과 공급 한도가 자동으로 무너지는 것은 아니다.

비트코인의 [BIP 360][p]은 아직 초안으로, 완전한 양자 내성 보호가 아니다. 11월 23일 [이더리움 재단의 Kev Wedderburn][e]은 해시 기반 서명과 커밋먼트 계획을 설명했다.

## 거래가 말해 주지 않는 것

소유자가 경고에 대응해 보관 방식을 바꿨을 수 있다. 다른 동기도 가능하다. 5월 [Galaxy의 Alex Thorn][t]은 뉴욕에서 휴면 주소 39,069개의 소유권을 주장하는 소송을 기록했다. 이번 보상 16건이 포함됐는지는 확인되지 않았다. 두 보도에 따르면 출발 주소 16개는 모두 소송 대상에 포함됐다. 관련 채굴 이력과 새로운 P2WSH 주소로의 이전은 조직적인 보관 방식 변경과 부합하지만, 이를 입증하지는 않는다.

유효한 거래만으로는 서명자가 원래 소유자인지, 도둑인지, 정부인지 알 수 없다. 국가가 비밀 능력을 갖췄을 가능성은 있지만, 여기에는 국가 개입의 증거가 없다.

독립적인 키 복원 시연이나 서로 관련 없는 소유자들의 확인된 무단 거래가 있다면 판단이 달라질 것이다. 그전에는 경고를 진지하게 받아들이되 우연을 증거로 보지 말자. 실제 공격이 가능해지기 전에 전환해야 한다. 그 이후에는 같은 서명이 소유자 또는 공격자를 나타낼 수 있기 때문이다.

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
