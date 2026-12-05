---
title: "If RSA Breaks, Who Gets to Read the Past?"
description: "A cryptographic breakthrough could expose old secrets, but only where the protocols and captured data permit it."
lang: en
slug: when-rsa-breaks
translationKey: when-rsa-breaks-2026
pubDatetime: 2026-12-02T09:04:00+07:00
draft: false
featured: false
tags: [technology]
---

Imagine a diplomatic cable intercepted today. Its contents may be irrelevant tomorrow, or they may shape negotiations a decade from now.

If RSA became practically breakable, could someone read that cable? **It depends on how its encryption keys were established.**

## Not a universal key

Older TLS connections using RSA key transport and email encrypted to an RSA key could be exposed if the necessary encrypted records had been retained. TLS 1.3 removed RSA key transport; breaking its RSA signature alone does not recover past session keys established with ephemeral elliptic-curve Diffie–Hellman (ECDHE). It would, however, threaten authentication and digital signatures.

A sufficiently capable quantum computer running Shor's algorithm would threaten both RSA and conventional elliptic-curve cryptography. AES-256 with independently protected keys is not broken by the same mechanism. Neither is every system automatically protected just because it uses AES-256: key establishment matters.

## The value of silence

A state with a secret breakthrough could have an intelligence advantage. Revealing it would encourage rivals to migrate, so keeping it confidential could be rational. This is a hypothetical incentive, not evidence that any state has achieved such a capability.

NIST calls the retrospective risk *harvest now, decrypt later*. Its 2024 standards include ML-KEM for establishing keys and ML-DSA and SLH-DSA for signatures. They are designed to resist quantum attacks, not guaranteed to withstand every future discovery.

The practical question is not when quantum computers will arrive. It is how long the information must remain secret, and how long it will take to replace vulnerable cryptography. Inventory dependencies and prioritize long-lived secrets before the threat becomes measurable.

---

- [Eric Rescorla, RFC 8446: TLS 1.3 (August 2018), §1.2 and Appendix E.8](https://www.rfc-editor.org/rfc/rfc8446.html)
- [NIST, What Is Post-Quantum Cryptography?](https://www.nist.gov/cybersecurity-and-privacy/what-post-quantum-cryptography)
- [NIST, First three finalized post-quantum standards (13 August 2024)](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards)
