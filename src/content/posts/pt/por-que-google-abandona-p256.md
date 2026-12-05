---
title: "Por que o Google abandona P-256, mas mantém P-384"
description: "Uma política de segurança concreta oferece evidência melhor que um rumor sobre o fim da criptografia de curvas elípticas."
lang: pt
slug: por-que-google-abandona-p256
translationKey: google-p256-p384-2026
pubDatetime: 2026-12-05T00:00:00+07:00
draft: false
featured: false
tags: [technology]
---

Em 4 de dezembro de 2026, Martin Shkreli divulgou alegações de seu Godel Terminal: uma quebra prática de P-256 e uma previsão atribuída a um executivo de tecnologia anônimo de que seria fácil quebrar curvas elípticas em breve. [O OfficeChai noticiou as alegações sobre P-256 e P = BQP em 5 de dezembro][rumor]. A previsão aparece em uma captura da publicação; não foi possível verificar independentemente a postagem original nem sua fonte. O [comunicado anterior do governo americano][nsa] confirma descobertas que afetam a criptografia existente, não o ataque ou a prova matemática mencionados no rumor.

## O que o Google realmente muda

Em 3 de dezembro, a [equipe de segurança do Chrome][chrome] anunciou que pretende deixar de confiar em chaves P-256 de autoridades certificadoras (CAs) a partir de 15 de março de 2027. É um prazo de política, não uma data prevista de ataque. O [Google Trust Services][gts] planeja suspender a emissão ECDSA até implantar chaves intermediárias P-384 ou mais fortes; não anunciou alterações imediatas na emissão RSA.

P-384 também é uma curva elíptica. Sob ataques clássicos convencionais, as [estimativas do NIST][nist] atribuem a P-256 segurança de 128 bits e a P-384 de 192 bits. A diferença estimada de trabalho é de cerca de 2^64 vezes. Um novo algoritmo pode alterar completamente essa relação. Manter a curva maior provisoriamente é compatível com a preocupação sobre as menores; não demonstra que todas as menores foram quebradas nem que as maiores estarão sempre seguras.

## O que mudaria a avaliação?

Uma prova de P = BQP implicaria, pelo [resultado de Shor][shor], algoritmos clássicos de tempo polinomial para problemas como fatoração e logaritmos discretos. Tempo polinomial não significa velocidade útil. Nenhuma prova pública foi encontrada.

O [Bitcoin][btc] e as [transações comuns do Ethereum][eth] usam secp256k1, não P-256. Um ataque específico a P-256 talvez não os afete. Um ataque geral a logaritmos discretos em curvas de tamanho semelhante poderia ameaçar a propriedade, especialmente quando as chaves públicas estão expostas. CAs podem mudar o tipo de chave; a migração de uma blockchain também exige consenso, suporte das carteiras e ação dos atuais detentores.

A evidência ausente mais valiosa é uma caracterização confiável das curvas afetadas e do custo computacional. Até lá, acelere a migração criptográfica avaliada, sem confundir um prazo, uma alegação anônima ou uma mudança de política com uma quebra demonstrada.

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
