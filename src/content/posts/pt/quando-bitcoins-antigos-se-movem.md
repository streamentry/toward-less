---
title: "Quando 800 bitcoins antigos se movem, o que sabemos de fato?"
description: "Um alerta criptográfico ligado à IA, bitcoins dormentes e a diferença entre assinatura válida e propriedade legítima."
lang: pt
slug: quando-bitcoins-antigos-se-movem
translationKey: old-bitcoin-moves-2026
pubDatetime: 2026-12-04T08:00:00+07:00
draft: false
featured: false
tags: [technology]
---

Segundo uma captura de uma publicação de [Galaxy Research (@glxyresearch)][g] em 3 de dezembro de 2026, dezesseis recompensas de mineração de 50 BTC, de dezembro de 2009 e janeiro de 2010, foram movimentadas pela primeira vez: 800 BTC, cerca de 47 milhões de dólares ao preço informado. Estavam inativas havia quase dezessete anos. Os números vêm da captura; a sequência original de publicações estava inacessível e as transações não foram reconstruídas de forma independente. [Crypto.news][c] e [Decrypt][d] também noticiaram a movimentação, citando a análise da Galaxy.

## Um alerta real, uma quebra não demonstrada

Em 2 de dezembro, [ONCD, NSA e CISA][n] confirmaram descobertas auxiliadas por IA que afetam a criptografia em uso, mas avaliaram que não representavam uma ameaça imediata e generalizada. [Oito empresas de tecnologia][o] apoiaram a aceleração da migração para padrões pós-quânticos.

Naquele dia, o criptógrafo [Filippo Valsorda][v] levantou a hipótese de uma fraqueza em curvas elípticas de 256 bits. É uma interpretação, não um ataque divulgado. A [RFC 9151 de abril de 2022][r] mostra que alguns parâmetros mais robustos já eram preferidos anos antes.

## Por que a propriedade está em risco

O Bitcoin usa secp256k1 nas [assinaturas ECDSA e Schnorr][b]. Se a recuperação de chaves privadas nessa curva se tornasse viável, chaves públicas expostas seriam um risco. O Ethereum compartilha o risco das assinaturas de contas; se curvas relacionadas forem afetadas, assinaturas de validadores e algumas provas também poderão ficar vulneráveis. A mineração e os limites de oferta não seriam automaticamente comprometidos.

O [BIP 360 do Bitcoin][p] ainda é um rascunho, não uma proteção pós-quântica completa. Em 23 de novembro, [Kev Wedderburn, da Ethereum Foundation][e], descreveu planos de assinaturas e compromissos baseados em hash.

## O que a movimentação não revela

Um proprietário pode estar mudando a custódia em resposta ao alerta. Há outro motivo possível: em maio, [Alex Thorn, da Galaxy][t], documentou uma ação judicial em Nova York reivindicando a propriedade de 39.069 endereços inativos. Não foi verificado aqui se as dezesseis recompensas estavam incluídas. Os dois veículos dizem que os dezesseis endereços de origem constavam da ação. O histórico de mineração em comum e as transferências para novos endereços P2WSH são compatíveis com uma migração coordenada de custódia, mas não a comprovam.

Uma transação válida não revela se quem assina é o proprietário original, um ladrão ou um governo. Uma capacidade estatal secreta é concebível; não há evidência aqui de envolvimento estatal.

Demonstrações independentes de recuperação de chaves ou gastos não autorizados confirmados de proprietários sem relação entre si mudariam a avaliação. Até lá, leve o alerta a sério sem tratar coincidência como prova. A migração deve preceder uma quebra prática: depois dela, a mesma assinatura pode representar o dono ou o atacante.

---

- [Galaxy Research (@glxyresearch), “In the early hours of Dec. 3,” December 3, 2026 (X status 2128485074375238082)][g]
- [ONCD, NSA and CISA, Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities, December 2, 2026][n]
- [OpenAI et al., Joint Statement on Transition to Post-Quantum Cryptography, December 2, 2026][o]
- [Filippo Valsorda, What to Make of the NSA Advisory, December 2, 2026][v]
- [D. Cooley, RFC 9151, April 2022][r]
- [Pieter Wuille, Jonas Nick and Tim Ruffing, BIP 340: Schnorr Signatures for secp256k1, January 19, 2020][b]
- [Hunter Beast, Ethan Heilman and Isabel Foxen Duke, BIP 360: Pay-to-Merkle-Root (P2MR), draft assigned December 18, 2024][p]
- [Kev Wedderburn, PQAI #0: Preparing Ethereum for a Post-Quantum, Post-AI World, November 23, 2026][e]
- [Alex Thorn, ‘Salomon Brothers’ Client Sues to Claim Legal Ownership of Satoshi’s Coins, May 27, 2026][t]
- [Lawrence Mondal, Bitcoin dormancy record falls as $47M in BTC moves after nearly 17 years, Crypto.news, December 3, 2026][c]
- [Jose Antonio Lanz, Satoshi-Era Bitcoin Stirs: Oldest-Ever Dormant Coins Move as Market Panics, Decrypt, December 3, 2026][d]


[g]: https://x.com/glxyresearch/status/2128485074375238082
[n]: https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/
[o]: https://openai.com/index/joint-statement-post-quantum-cryptography/
[v]: https://words.filippo.io/nsa-advisory/
[r]: https://www.rfc-editor.org/rfc/rfc9151.html
[b]: https://bips.dev/340/
[p]: https://bips.dev/360/
[e]: https://blog.ethereum.org/en/2026/11/23/pqai-0
[t]: https://www.galaxy.com/insights/research/satoshi-bitcoin-salomon-brothers-patoshi-abandoned-property-new-york-noah-doe-lawsuit

[c]: https://crypto.news/bitcoin-dormancy-record-800-btc/
[d]: https://decrypt.co/384507/satoshi-era-bitcoin-stirs-oldest-ever-dormant-coins-move
