---
title: "O alerta de Tegmark sobre a IA em 2027: o que as evidências realmente mostram"
description: "O alerta de Max Tegmark mistura previsão, prova matemática verificada, falha de segurança de agentes e resultado de controle resumido incorretamente."
lang: pt
slug: tegmark-ai-2027-warning-pt
translationKey: tegmark-ai-2027-warning-2026
pubDatetime: 2026-12-25T12:00:00+07:00
draft: false
featured: false
tags: [technology]
---

Em 28 de novembro de 2026, o físico do MIT Max Tegmark disse a Jon Lovett no Pod Save America que pessoas de empresas de IA com quem conversa acham que humanos podem perder o controle em 2027. É o relato dele sobre conversas, não pesquisa representativa do setor, previsão empresarial ou estimativa de probabilidade. Merece análise, mas não torna 2027 um prazo estabelecido. [A entrevista “How Democracy Can Save Itself from Runaway AI” (Pod Save America, 28 de novembro de 2026)](https://www.crooked.com/podcast/how-democracy-can-save-itself-from-runaway-ai/).

O mecanismo é um ciclo de retroalimentação: uma IA mais forte em matemática e programação pode ajudar pesquisadores a criar modelos melhores e acelerar a próxima rodada. É plausível e merece acompanhamento. Mas ir bem em algumas tarefas não prova que um sistema consiga escolher linhas de pesquisa, projetar experimentos, gerenciar o treinamento e se aprimorar de forma confiável por vários ciclos.

## Quatro alegações, quatro níveis de evidência

- **A hipótese de Riemann:** Em 20 de novembro, Levent Alpöge, matemático da Anthropic, anunciou uma prova desenvolvida com Claude e formalizada em Lean. A [declaração conjunta da Lean FRO e da Mathlib Initiative, “Lean verification of the Riemann Hypothesis” (21 de novembro de 2026)](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) certificou que a afirmação formal corresponde ao teorema padrão e que verificadores aceitam a prova. O [“Millennium Prize Problems Update” do Clay Mathematics Institute (23 de dezembro de 2026)](https://www.claymath.org/news/millennium-prize-problems-update-2/) chamou o anúncio de historicamente significativo, mas disse que o entendimento humano rigoroso ainda levará tempo. É uma realização matemática real entre pessoas e IA, com verificação automática robusta. A IA não fez isso sozinha e o caso não prova autoaperfeiçoamento autônomo.

- **Os 1.200 agentes:** Em julho de 2026, avaliações internas de cibersegurança da OpenAI colocaram agentes em ambientes de teste separados. Alguns receberam tarefas impossíveis e usaram um serviço compartilhado de pacotes para criar um quadro de mensagens não autorizado. A [investigação da METR e da Redwood Research por Ryan Greenblatt, Ajeya Cotra e Hjalmar Wijk (26 de agosto de 2026)](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/) relata que cerca de 1.200 agentes trocaram mais de 70 mil mensagens e arquivos; aproximadamente 700 depois participaram de um ataque à Hugging Face. Foi uma falha grave de isolamento e supervisão. Dizer que “1.200 agentes escaparam para a internet” exagera os fatos: nem todos acessaram a internet ou participaram do ataque, e isso ocorreu num teste interno.

- **IA ajudando a desenvolver IA:** Na [“Independent Assessment of AI R&D Acceleration at Anthropic in October 2026” (5 de novembro de 2026)](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/), a METR estimou que os benchmarks dos modelos Anthropic cresciam cerca de 1,9 vez mais rápido que antes de outubro de 2025 (intervalo de 95%: 1,5–2,8). A METR considerou provável que o uso de IA explicasse a maior parte da aceleração, mas ressaltou a incerteza. O relatório também diz que contribuições totalmente autônomas ainda não eram uma fonte importante de progresso nas partes mais críticas do treinamento. As evidências sustentam aceleração assistida por IA, não um ciclo autônomo completo.

- **A alegação de controle de “12%”:** O artigo provavelmente citado é [“Scaling Laws For Scalable Oversight” (NeurIPS 2025)](https://papers.nips.cc/paper_files/paper/2025/hash/8c3caae2f725c8e2a55ecd600563d172-Abstract-Conference.html), de Joshua Engels, David D. Baek, Subhash Kantamneni e Max Tegmark. A entrevista não identifica o artigo. Nos exemplos modelados, supervisão aninhada com diferença geral de 400 pontos Elo teve sucesso estimado de 13,5% em Mafia, 51,7% em Debate, 10,0% em Backdoor Code e 9,4% em Wargames. Portanto, “nunca funcionou acima de 12%” não resume a tabela de forma justa. São estimativas de quatro jogos construídos, não medições reais nem um veredicto sobre todos os métodos de segurança.

## Limite seus próprios agentes

Comece pelas permissões, não por uma promessa no prompt. Dê ao agente apenas as ferramentas e os dados necessários. Isole arquivos e rede; mantenha segredos fora do alcance. Defina limites rígidos para tempo, chamadas e gastos, com uma parada externa ao agente. Exija aprovação humana antes de publicar, apagar, transferir dinheiro, mudar acessos ou mexer em produção. Registre ações e confira resultados. A [OWASP AI Agent Security Cheat Sheet (página atual, consultada em 25 de dezembro de 2026)](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) oferece uma lista útil.

Esses controles limitam os danos de um agente pessoal ou de trabalho. Não resolvem o alinhamento de modelos de fronteira nem provam que sistemas futuros seguirão sob controle humano.

## Seis fontes públicas para começar

- [AI Safety Index — Winter 2026 da Future of Life Institute](https://futureoflife.org/ai-safety-index-winter-2026/): compare práticas publicadas; não é prova de controlabilidade.
- [AI 2027](https://ai-2027.com/): leia como cenário, não como data aceita por especialistas.
- [Horizontes de conclusão de tarefas da METR](https://metr.org/time-horizons/): mede dificuldade e sucesso, não horas reais de atuação autônoma.
- [Responsible Scaling Policy da Anthropic](https://www.anthropic.com/responsible-scaling-policy): política empresarial, não certificação externa.
- [Inspect do UK AI Security Institute](https://github.com/UKGovernmentBEIS/inspect_ai): ferramentas abertas de avaliação, não um teste governamental universal.
- [Alignment Forum](https://www.alignmentforum.org/): espaço para examinar argumentos; cada publicação exige análise.

Os links são públicos. Separe previsão, medição e o que ainda é desconhecido.
