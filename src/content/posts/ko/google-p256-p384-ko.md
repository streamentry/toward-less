---
title: "구글은 왜 P-256을 버리고 P-384는 유지할까?"
description: "타원곡선 암호의 종말이라는 소문보다 구체적인 보안 정책이 더 유용한 증거다."
lang: ko
slug: google-p256-p384-ko
translationKey: google-p256-p384-2026
pubDatetime: 2026-12-05T00:00:00+07:00
draft: false
featured: false
tags: [technology]
---

2026년 12월 4일 Martin Shkreli는 자신이 운영하는 Godel Terminal의 주장을 전했다. P-256이 실용적으로 깨졌다는 주장과 타원곡선을 머지않아 쉽게 공격할 수 있다는 익명의 기술기업 CEO의 전망이다. [OfficeChai는 12월 5일 P-256과 P = BQP 주장을 보도했다][rumor]. CEO의 전망은 게시물 캡처에서 볼 수 있지만 원본 게시물과 출처를 독립적으로 검증하지 못했다. [앞선 미국 정부의 성명][nsa]은 기존 암호에 영향을 주는 발견을 확인했을 뿐, 소문의 공격이나 수학적 증명을 확인하지 않았다.

## 구글이 실제로 바꾸는 것

12월 3일 [Chrome 보안팀][chrome]은 2027년 3월 15일부터 P-256을 사용하는 인증기관(CA)의 키를 신뢰하지 않을 계획이라고 발표했다. 이는 정책 시행 기한이지 공격 예정일이 아니다. [Google Trust Services][gts]는 P-384 이상의 중간 키를 배포할 때까지 ECDSA 인증서 발급을 일시 중단할 계획이며, RSA 발급에는 즉각적인 변경을 발표하지 않았다.

P-384 역시 타원곡선이다. 기존 고전적 공격 모델에서 [NIST의 추정][nist]은 P-256에 128비트, P-384에 192비트의 보안 강도를 부여한다. 추정 연산량 차이는 약 2^64 배다. 새로운 알고리즘이 이 관계를 완전히 바꿀 수도 있다. 더 큰 곡선을 과도기 대안으로 유지하는 것은 작은 곡선에 대한 우려와 양립하지만, 작은 곡선이 모두 깨졌다거나 큰 곡선이 영구히 안전하다는 증거는 아니다.

## 어떤 증거가 판단을 바꿀까?

P = BQP가 증명되면 [Shor의 결과][shor]를 통해 소인수분해와 이산로그 등의 문제에 고전적 다항시간 알고리즘이 존재함을 알 수 있다. 다항시간이 실용적인 속도를 뜻하는 것은 아니다. 공개된 증명은 찾지 못했다.

[비트코인][btc]과 일반 [이더리움 거래][eth]는 P-256이 아닌 secp256k1을 사용한다. P-256에만 해당하는 공격은 이들을 비켜갈 수 있다. 비슷한 크기의 곡선에서 이산로그를 푸는 일반적인 공격이라면, 특히 공개 키가 노출된 경우 소유권이 위협받을 수 있다. 인증기관은 키 유형을 바꿀 수 있지만 블록체인 전환에는 합의, 지갑 지원, 기존 보유자의 조치도 필요하다.

가장 중요한 미확인 증거는 어떤 곡선이 영향을 받고 연산 비용이 얼마나 드는지에 대한 신뢰할 만한 설명이다. 그때까지는 평가된 암호 기술로의 전환을 앞당기되 기한, 익명의 주장, 정책 변화를 입증된 공격과 혼동하지 말자.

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
