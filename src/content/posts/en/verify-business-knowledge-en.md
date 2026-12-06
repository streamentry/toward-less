---
title: "Can We Verify Business Knowledge Without Mastering It?"
description: "A zero-knowledge-inspired approach to specifications that engineers and AI can trust within explicit limits."
lang: en
slug: verify-business-knowledge-en
translationKey: verify-business-knowledge-2026
pubDatetime: 2026-12-06T11:00:00+07:00
draft: false
featured: false
tags: [technology]
---

An engineer asked to automate an import-export workflow faces a dilemma. Learning the entire trade takes time, yet coding from an incomplete specification can be expensive. Can the engineer verify that a specification is ready without becoming a domain expert?

## What zero knowledge teaches us

In [Goldwasser, Micali and Rackoff's 1989 paper][zk], a zero-knowledge proof establishes a formal proposition without conveying additional knowledge beyond its truth. The analogy is useful: verifying a claim can be a different job from discovering it.

But business requirements are not mathematical propositions with an agreed formal model. A consistent document can omit a customs exception that nobody reviewing it knows about. No inspection of that document alone can establish that it captures the whole business.

## A specification that carries its evidence

Consider a proposed handoff contract. Before implementation, each workflow should provide:

- A bounded scope, actors, inputs, outputs and state transitions, including exceptions.
- Explicit rules, their sources, accountable owners and a record of unresolved assumptions.
- Concrete acceptance tests with expected results, including failure cases.
- Independent evidence: representative historical transactions, authoritative rules and confirmation by domain experts.

The engineer checks consistency and testability; the domain owner validates the model against reality. [NASA's systems engineering handbook, section 2.4][nasa], makes a related distinction: verification checks conformity to requirements, while validation checks suitability for the intended use.

## The experiment

Pick one narrow workflow, such as approving a shipment. Ask the expert to supply cases, then reserve some historical cases for independent testing. Have the engineering team implement against the contract, compare results with the reserved cases, and investigate discrepancies with the expert. Passing is evidence within that scope, not proof of universal completeness.

This is a proposal, not a cryptographic guarantee. Engineers still need enough knowledge to challenge assumptions and identify unsafe behavior. As AI reduces coding effort, the scarce skill may increasingly be turning tacit business knowledge into evidence-backed, testable specifications. The goal is minimum necessary knowledge, not zero knowledge.

[zk]: https://doi.org/10.1137/0218012 "Shafi Goldwasser, Silvio Micali and Charles Rackoff, The Knowledge Complexity of Interactive Proof Systems (February 1989)"
[nasa]: https://www.nasa.gov/reference/2-4-distinctions-between-product-verification-and-product-validation/ "NASA Systems Engineering Handbook, Section 2.4: Distinctions between Product Verification and Product Validation"
