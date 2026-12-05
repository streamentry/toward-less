---
title: "如果 RSA 被攻破，谁能读到过去的秘密？"
description: "密码学突破可能暴露旧秘密，但影响取决于协议和留存的数据。"
lang: zh
slug: when-rsa-breaks-zh
translationKey: when-rsa-breaks-2026
pubDatetime: 2026-12-02T09:04:00+07:00
draft: false
featured: false
tags: [technology]
---

今天被截获的一封外交电报，明天可能已无价值，也可能影响十年后的谈判。如果 RSA 能在现实中被攻破，别人就能读到它吗？**这取决于加密密钥是如何建立的。**

## 不是万能钥匙

使用 RSA 传输密钥的旧版 TLS 连接，以及用 RSA 公钥加密的邮件，在必要密文被保存的情况下可能泄露。TLS 1.3 已取消 RSA 密钥传输；仅攻破 RSA 签名，无法恢复通过临时椭圆曲线 Diffie–Hellman（ECDHE）建立的旧会话密钥，但身份认证和数字签名会受到威胁。

足够强大的量子计算机运行 Shor 算法，将同时威胁 RSA 和传统椭圆曲线密码。独立保护密钥的 AES-256 不会被同一机制攻破；但使用 AES-256 并不自动使整个系统安全，密钥建立方式仍然重要。

## 沉默的价值

秘密获得突破的国家可能拥有情报优势。公开成果会促使对手迁移系统，因此保密可能是理性的选择。这只是对动机的推断，并非任何国家已具备这种能力的证据。

NIST 将这种追溯性风险称为“现在收集，未来解密”。2024 年发布的标准包括用于密钥建立的 ML-KEM，以及用于签名的 ML-DSA 和 SLH-DSA。它们旨在抵御量子攻击，但不保证抵御未来的一切发现。

实际问题是信息需要保密多久，以及更换脆弱密码需要多久。现在就应梳理依赖关系，优先保护长期秘密。

---

- [Eric Rescorla, RFC 8446: TLS 1.3 (August 2018), §1.2 and Appendix E.8](https://www.rfc-editor.org/rfc/rfc8446.html)
- [NIST, What Is Post-Quantum Cryptography?](https://www.nist.gov/cybersecurity-and-privacy/what-post-quantum-cryptography)
- [NIST, First three finalized post-quantum standards (13 August 2024)](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards)
