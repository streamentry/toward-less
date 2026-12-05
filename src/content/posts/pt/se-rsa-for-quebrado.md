---
title: "Se o RSA for quebrado, quem poderá ler os segredos do passado?"
description: "A exposição de segredos antigos depende dos protocolos utilizados e dos dados armazenados."
lang: pt
slug: se-rsa-for-quebrado
translationKey: when-rsa-breaks-2026
pubDatetime: 2026-12-02T09:04:00+07:00
draft: false
featured: false
tags: [technology]
---

Um telegrama diplomático interceptado hoje pode perder valor amanhã ou influenciar uma negociação daqui a dez anos. Se fosse possível quebrar o RSA na prática, seria possível lê-lo? **Depende de como as chaves de criptografia foram estabelecidas.**

## Não existe uma chave universal

Conexões TLS antigas que transportavam chaves com RSA e e-mails cifrados com RSA poderiam ser expostos caso os registros necessários tenham sido guardados. O TLS 1.3 eliminou esse transporte: quebrar apenas a assinatura RSA não recupera chaves de sessões antigas estabelecidas por Diffie–Hellman efêmero de curva elíptica (ECDHE), mas ameaça a autenticação e as assinaturas digitais.

Um computador quântico suficientemente potente executando o algoritmo de Shor ameaçaria tanto RSA quanto a criptografia convencional de curvas elípticas. AES-256 com chaves protegidas de forma independente não é quebrado pelo mesmo mecanismo. Ainda assim, usar AES-256 não torna todo o sistema automaticamente seguro: o estabelecimento das chaves importa.

## O valor do silêncio

Um Estado que alcançasse esse avanço em segredo poderia obter uma vantagem de inteligência. Revelá-lo estimularia os rivais a migrar, tornando o sigilo uma escolha racional. É uma hipótese sobre incentivos, não prova de que algum país tenha essa capacidade.

O NIST chama o risco retrospectivo de coletar agora, decifrar depois. Seus padrões de 2024 incluem ML-KEM para estabelecer chaves e ML-DSA e SLH-DSA para assinaturas. Foram concebidos para resistir a ataques quânticos, não para garantir resistência a qualquer descoberta futura.

A questão prática é por quanto tempo as informações precisam ficar secretas e quanto tempo levará para substituir a criptografia vulnerável. Inventariar dependências e priorizar segredos duradouros é uma medida sensata.

---

- [Eric Rescorla, RFC 8446: TLS 1.3 (August 2018), §1.2 and Appendix E.8](https://www.rfc-editor.org/rfc/rfc8446.html)
- [NIST, What Is Post-Quantum Cryptography?](https://www.nist.gov/cybersecurity-and-privacy/what-post-quantum-cryptography)
- [NIST, First three finalized post-quantum standards (13 August 2024)](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards)
