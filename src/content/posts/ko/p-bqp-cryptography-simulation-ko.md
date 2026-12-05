---
title: "P = BQP라면 실제로 무엇이 무너질까?"
description: "수학적 소문과 실제 보안 경고, 그리고 시뮬레이션에 관한 잘못된 추론."
lang: ko
slug: p-bqp-cryptography-simulation-ko
translationKey: p-bqp-cryptography-simulation-2026
pubDatetime: 2026-12-05T07:20:00+07:00
draft: false
featured: false
tags: [technology]
---

2026년 12월 4일 일론 머스크는 우리가 시뮬레이션에 살고 있다면 양자 컴퓨터가 고전 컴퓨터보다 뛰어나지 않을 것이라고 주장했다. MIT에서 P = BQP를 증명했다는 미확인 소문을 논의하는 글에 대한 답변이었다. 확인 당시 X 원문에는 접근할 수 없었지만 공개 미러에서 답변을 볼 수 있었다.

## 확인된 사실

12월 2일 ONCD, NSA, CISA는 첨단 AI 기업들이 기존 암호 기술 일부에 영향을 주는 발견을 공개했다고 발표했다. 이들의 평가로는 아직 즉각적이고 광범위한 위협은 아니다. NSA는 국가 안보 시스템에 양자내성암호로의 전환을 앞당길 것도 촉구했다. 어느 발표도 P = BQP 증명이나 RSA, ECC의 해독을 확인하지 않았다. 12월 5일까지 해당 등식의 공개 증명은 발견되지 않았다.

## 등식의 의미

P는 결정론적 고전 컴퓨터로 다항 시간에 풀 수 있는 결정 문제의 집합이고, BQP는 오차가 일정 한도 이내인 양자 계산을 허용한다. P = BQP라면 Shor가 1995년에 연구한 문제의 결정 버전을 통해 소인수분해와 이산로그의 고전적 다항 시간 알고리즘이 존재하게 된다. RSA, 타원곡선 암호, 기존 Diffie–Hellman의 난이도 가정은 점근적으로 무너진다. 그러나 다항 시간이 실용적이라는 뜻은 아니다. n^100 단계는 실제 키 크기에서 여전히 쓸모없을 수 있다.

이 등식은 P = NP를 함의하지 않고 AES나 격자 기반 양자내성암호를 자동으로 깨뜨리지 않으며 모든 양자 샘플링을 고전적으로 효율 있게 모사할 수 있다는 증명도 아니다. 결정 문제에서 양자 가속의 핵심 논거 하나가 약해지는 것이지 양자 하드웨어의 모든 용도가 사라지는 것은 아니다.

## 시뮬레이션은 설명이 아니다

외부의 고전 컴퓨터가 막대한 비용으로 양자 우주를 시뮬레이션할 수 있다. 그 안의 양자 컴퓨터는 여전히 내부 고전 컴퓨터보다 빠를 수 있다. 외부 시뮬레이터 자체가 양자 시스템이거나 다른 물리 법칙을 따를 수도 있다. 머스크의 직관에는 외부 자원과 내부 계산의 관계에 대한 추가 가정이 필요하다.

P = BQP도 그 부정도 우리가 시뮬레이션에 사는지를 결정하지 못한다.

## 실질적 결과

AI는 이러한 복잡도 문제를 풀거나 대형 양자 컴퓨터를 기다리지 않고도 더 빠른 고전 암호분석 알고리즘을 발견할 수 있다. 이 가능성은 전환을 더 시급하게 만들지만 공황의 이유는 아니다. 암호 의존성을 파악하고 장기 비밀을 보호하며 NIST의 ML-KEM, ML-DSA, SLH-DSA 같은 평가된 표준에 따라 갱신을 계획하자. 미래의 모든 발견에 대한 보장은 아니다. 확인된 경고에는 행동하고 소문에 대한 판단은 보류하자.

---

- [Elon Musk (@elonmusk), X reply on simulation and quantum computing, 4 December 2026, status 2128761109532287270](https://x.com/elonmusk/status/2128761109532287270) ([mirror](https://nitter.cf/elonmusk/with_replies)).
- [PQprobe, AI Cryptography Rumors: The Response Is Rotation Either Way, 28 November 2026](https://pqprobe.com/blog/ai-cryptography-rumors-rotation).
- [ONCD, NSA and CISA, Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities, 2 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/).
- [NSA, Immediate Transition to Post-Quantum Cryptography, 2 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/).
- [Peter W. Shor, Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer, 1995](https://arxiv.org/abs/quant-ph/9508027).
- [NIST, Approval of Three Post-Quantum Cryptography Standards, 13 August 2024](https://csrc.nist.gov/news/2024/postquantum-cryptography-fips-approved).
