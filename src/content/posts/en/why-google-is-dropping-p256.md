---
title: "Why Google Is Dropping P-256 but Keeping P-384"
description: "A concrete security policy offers better evidence than a rumor about the end of elliptic-curve cryptography."
lang: en
slug: why-google-is-dropping-p256
translationKey: google-p256-p384-2026
pubDatetime: 2026-12-05T00:00:00+07:00
draft: false
featured: false
tags: [technology]
---

On December 4, 2026, Martin Shkreli relayed claims from his Godel Terminal, including a practical break of P-256 and a prediction attributed to an unnamed technology CEO that elliptic curves could soon be easy to break. [OfficeChai reported the P-256 and P = BQP claims on December 5][rumor]. The CEO prediction is visible in a screenshot of Shkreli's post; the original post and its source could not be independently verified. The earlier [US government statement][nsa] confirms discoveries affecting existing cryptography, not the rumored attack or mathematical proof.

## Watch what Google changes

On December 3, the [Chrome Security Team][chrome] announced that Chrome intends to stop trusting certificate-authority keys using P-256 on March 15, 2027. This is a policy deadline, not a predicted date of attack. [Google Trust Services][gts] plans to suspend ECDSA issuance until stronger intermediate keys, P-384 or higher, are deployed; it announced no immediate change to RSA issuance.

P-384 is also an elliptic curve. Under conventional classical attacks, [NIST's estimates][nist] place P-256 at 128 bits of security and P-384 at 192 bits. That is a factor of roughly 2^64 in estimated work. A new algorithm could alter the relationship completely. Keeping the larger curve as a bridge is consistent with concern about smaller curves; it proves neither that all smaller curves are broken nor that larger ones are safe indefinitely.

## What would change the picture?

A proof of P = BQP would imply polynomial-time classical algorithms for problems including factoring and discrete logarithms, via [Shor's result][shor]. Polynomial time need not mean usable speed. No public proof was found.

[Bitcoin][btc] and ordinary [Ethereum transactions][eth] use secp256k1, not P-256. An attack specific to P-256 might spare them. A general attack on elliptic-curve discrete logarithms at similar sizes could threaten ownership, particularly where public keys are exposed. Internet certificate authorities can change key types; blockchain migration also requires consensus, wallet support and action by existing holders.

The most valuable missing evidence is a credible characterization of which curves are affected, at what computational cost. Until then, accelerate evaluated cryptographic migration without mistaking a deadline, an anonymous claim or a change in policy for a demonstrated break.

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
