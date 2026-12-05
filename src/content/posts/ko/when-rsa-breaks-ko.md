---
title: "RSA가 깨진다면 누가 과거의 비밀을 읽을 수 있을까?"
description: "오래된 비밀의 노출 여부는 사용한 프로토콜과 보관된 데이터에 달려 있다."
lang: ko
slug: when-rsa-breaks-ko
translationKey: when-rsa-breaks-2026
pubDatetime: 2026-12-02T09:04:00+07:00
draft: false
featured: false
tags: [technology]
---

오늘 가로챈 외교 전문은 내일 가치를 잃을 수도, 10년 뒤 협상에 영향을 줄 수도 있다. RSA를 현실적으로 깰 수 있게 된다면 그 전문을 읽을 수 있을까? **암호화 키를 어떻게 설정했는지에 달려 있다.**

## 만능 열쇠는 아니다

RSA로 키를 전송하는 구형 TLS 연결이나 RSA 키로 암호화한 이메일은 필요한 암호문이 보관되었다면 노출될 수 있다. TLS 1.3은 RSA 키 전송을 없앴다. RSA 서명만 깨뜨려서는 임시 타원곡선 디피-헬먼(ECDHE)으로 설정한 과거 세션 키를 복구할 수 없지만, 인증과 디지털 서명은 위협받는다.

쇼어 알고리즘을 실행할 수 있을 만큼 강력한 양자 컴퓨터는 RSA와 기존 타원곡선 암호 모두를 위협한다. 독립적으로 보호된 키를 쓰는 AES-256은 같은 방식으로 깨지지 않는다. 그러나 AES-256 사용만으로 전체 시스템이 안전해지는 것은 아니다. 키 설정 방식이 중요하다.

## 침묵의 가치

이 돌파구를 비밀리에 확보한 국가에는 정보상의 우위가 생길 수 있다. 공개하면 경쟁국의 전환을 촉진할 것이므로 비밀 유지가 합리적일 수 있다. 이는 유인에 대한 가설이지, 어느 국가가 이미 이 능력을 갖췄다는 증거가 아니다.

NIST는 이러한 소급 위험을 지금 수집하고 나중에 복호화하는 공격이라고 부른다. 2024년 표준에는 키 설정용 ML-KEM과 서명용 ML-DSA 및 SLH-DSA가 포함된다. 양자 공격에 저항하도록 설계되었지만 미래의 모든 발견에 대한 보장은 아니다.

실무적인 질문은 정보를 얼마나 오래 비밀로 유지해야 하는지, 취약한 암호를 교체하는 데 얼마나 걸리는지다. 의존성을 파악하고 장기간 가치가 있는 비밀을 우선 보호해야 한다.

---

- [Eric Rescorla, RFC 8446: TLS 1.3 (August 2018), §1.2 and Appendix E.8](https://www.rfc-editor.org/rfc/rfc8446.html)
- [NIST, What Is Post-Quantum Cryptography?](https://www.nist.gov/cybersecurity-and-privacy/what-post-quantum-cryptography)
- [NIST, First three finalized post-quantum standards (13 August 2024)](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards)
