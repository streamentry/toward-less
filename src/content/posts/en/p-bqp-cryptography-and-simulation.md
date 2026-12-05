---
title: "If P = BQP, What Actually Breaks?"
description: "A cryptographic rumor, a real security warning, and a mistaken inference about simulated reality."
lang: en
slug: p-bqp-cryptography-and-simulation
translationKey: p-bqp-cryptography-simulation-2026
pubDatetime: 2026-12-05T07:20:00+07:00
draft: false
featured: false
tags: [technology]
---

On December 4, 2026, Elon Musk suggested that quantum computers would not outperform classical ones if we lived in a simulation. His reply followed an unverified rumor that P = BQP had been proved at MIT. The original X link was inaccessible during checking; the reply was visible in a public mirror.

## What is confirmed

On December 2, ONCD, NSA and CISA announced that frontier AI companies had disclosed findings affecting some existing cryptography. They assessed that these findings did not yet pose an immediate, widespread threat. NSA separately urged national security systems to accelerate their migration to post-quantum cryptography. Neither announcement identifies a proof of P = BQP or confirms that RSA or ECC has been broken. As of December 5, no public proof of the rumored equality was found.

## What the equation would mean

P consists of decision problems solvable in deterministic classical polynomial time; BQP allows quantum computation with bounded error. If P = BQP, efficient classical algorithms would exist for factoring and discrete logarithms, through the decision versions of the problems addressed by Shor in 1995. The hardness assumptions behind RSA, elliptic-curve cryptography and ordinary Diffie–Hellman would fail asymptotically. But polynomial time is not necessarily practical time: an algorithm taking n^100 steps could still be useless at real key sizes.

The equality would not imply P = NP, automatically break AES or lattice-based post-quantum schemes, or prove that every quantum sampling task can be efficiently simulated classically. It would undermine a central argument for quantum speedups on decision problems, not eliminate every use of quantum hardware.

## A simulation is not an explanation

Even a classical external computer could simulate a quantum universe at enormous cost. Quantum machines inside that universe could still outperform its internal classical machines. Or the external simulator might itself be quantum or follow physics unlike ours. Musk's intuition would require additional assumptions about the simulator's resources and its relation to our own computation.

Neither P = BQP nor its negation settles whether we inhabit a simulation.

## The practical consequence

AI could discover a faster classical cryptanalytic algorithm without resolving either complexity question or waiting for a large quantum computer. That possibility makes migration more urgent, not a reason to panic. Inventory cryptographic dependencies, protect long-lived secrets, and plan upgrades using evaluated standards such as NIST's ML-KEM, ML-DSA and SLH-DSA. They are not guarantees against future discoveries. Act on the confirmed warning; reserve judgment on the rumor.

---

- [Elon Musk (@elonmusk), X reply on simulation and quantum computing, 4 December 2026, status 2128761109532287270](https://x.com/elonmusk/status/2128761109532287270) ([mirror](https://nitter.cf/elonmusk/with_replies)).
- [PQprobe, AI Cryptography Rumors: The Response Is Rotation Either Way, 28 November 2026](https://pqprobe.com/blog/ai-cryptography-rumors-rotation).
- [ONCD, NSA and CISA, Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities, 2 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/).
- [NSA, Immediate Transition to Post-Quantum Cryptography, 2 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/).
- [Peter W. Shor, Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer, 1995](https://arxiv.org/abs/quant-ph/9508027).
- [NIST, Approval of Three Post-Quantum Cryptography Standards, 13 August 2024](https://csrc.nist.gov/news/2024/postquantum-cryptography-fips-approved).
