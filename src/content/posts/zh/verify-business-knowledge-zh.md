---
title: "不必精通整个行业，也能验证业务知识吗？"
description: "借鉴零知识证明的思路，构建有证据支撑、可验证的业务规格。"
lang: zh
slug: verify-business-knowledge-zh
translationKey: verify-business-knowledge-2026
pubDatetime: 2026-12-06T11:00:00+07:00
draft: false
featured: false
tags: [technology]
---

一名工程师接到自动化进出口流程的任务，会面临两难：学透整个行业需要时间，而依据不完整的规格编写代码可能代价高昂。工程师能否在不成为领域专家的情况下，判断规格是否可以进入开发阶段？

## 零知识证明带来的启发

在[戈德瓦瑟、米卡利和拉科夫1989年的论文][zk]中，零知识证明能够确立一个形式化命题，而不传递命题为真之外的额外知识。这个类比有启发性：验证一个主张与发现它，可以是不同的工作。

但业务需求并非已经拥有公认形式模型的数学命题。一份内部一致的文档仍可能遗漏所有审阅者都不知道的海关例外规定。仅凭检查文档本身，无法确定它涵盖了整个业务。

## 让规格自带证据

可以尝试建立一份交接契约。实施前，每个流程应提供：

- 明确的范围、参与角色、输入、输出和状态转换，包括例外情况。
- 明确的规则、来源、责任人，以及尚未解决的假设记录。
- 具体的验收测试与预期结果，包括失败情形。
- 独立证据：有代表性的历史交易、权威规则及领域专家的确认。

工程师检查一致性和可测试性，业务负责人则用现实验证模型。[NASA《系统工程手册》第2.4节][nasa]也作出了类似区分：verification检查是否符合要求，validation检查是否适合预定用途。

## 一个实验

选取一个狭窄的流程，例如批准发货。请专家提供案例，并留出部分历史案例用于独立测试。让工程团队依据契约实施，对比保留案例的结果，再与专家共同调查差异。通过测试只是该范围内的证据，并非普遍完备性的证明。

这是一个提议，不是密码学保证。工程师仍需要足够的知识来质疑假设并识别不安全行为。随着人工智能减少编码工作，稀缺能力或许越来越在于将隐性的业务知识转化为有证据、可测试的规格。目标是最低限度的必要知识，而非零知识。

[zk]: https://doi.org/10.1137/0218012 "Shafi Goldwasser, Silvio Micali and Charles Rackoff, The Knowledge Complexity of Interactive Proof Systems (February 1989)"
[nasa]: https://www.nasa.gov/reference/2-4-distinctions-between-product-verification-and-product-validation/ "NASA Systems Engineering Handbook, Section 2.4: Distinctions between Product Verification and Product Validation"
