---
title: "업무를 완전히 익히지 않고도 업무 지식을 검증할 수 있을까?"
description: "영지식 증명에서 영감을 얻은, 근거가 있고 테스트할 수 있는 명세에 관한 제안."
lang: ko
slug: verify-business-knowledge-ko
translationKey: verify-business-knowledge-2026
pubDatetime: 2026-12-06T11:00:00+07:00
draft: false
featured: false
tags: [technology]
---

수출입 업무 자동화를 맡은 엔지니어는 딜레마에 빠진다. 분야 전체를 배우는 데는 시간이 걸리지만, 불완전한 명세를 기반으로 코드를 작성하면 큰 비용이 발생할 수 있다. 분야 전문가가 되지 않고도 명세가 구현 준비를 마쳤는지 검증할 수 있을까?

## 영지식 증명에서 배우는 것

[골드바서, 미칼리, 랙오프의 1989년 논문][zk]에서 영지식 증명은 형식적 명제가 참이라는 사실 이외의 지식을 전달하지 않고 그 참됨을 확립한다. 이 비유는 유용하다. 어떤 주장을 검증하는 일과 그것을 발견하는 일은 서로 다를 수 있다.

하지만 업무 요구사항은 합의된 형식 모델을 갖춘 수학적 명제가 아니다. 일관된 문서라도 모든 검토자가 모르는 통관 예외를 빠뜨릴 수 있다. 문서만 검토해서는 전체 업무가 포함되었는지 확립할 수 없다.

## 근거를 담은 명세

인수인계 계약을 제안해 보자. 구현하기 전에 각 업무 흐름에는 다음이 필요하다.

- 명확한 범위, 담당 역할, 입력과 출력, 상태 전이 및 예외.
- 명시적인 규칙, 출처, 책임자, 해결되지 않은 가정의 기록.
- 예상 결과를 명시한 구체적인 인수 테스트와 실패 사례.
- 독립적인 근거: 대표적인 과거 거래, 권위 있는 규정, 분야 전문가의 확인.

엔지니어는 일관성과 테스트 가능성을 확인하고 업무 책임자는 모델을 현실에 비추어 검토한다. [NASA 시스템 엔지니어링 핸드북 2.4절][nasa]도 유사하게 구분한다. verification은 요구사항에 부합하는지, validation은 의도된 용도에 적합한지 확인한다.

## 실험

선적 승인처럼 좁은 업무 흐름 하나를 선택한다. 전문가에게 사례를 요청하고 과거 사례 일부는 독립 테스트용으로 남겨 둔다. 엔지니어링 팀은 계약에 따라 구현하고, 남겨 둔 사례와 결과를 비교한 뒤 전문가와 함께 차이를 조사한다. 통과는 해당 범위 안에서의 근거이지, 보편적 완전성의 증명이 아니다.

이는 제안이지 암호학적 보장이 아니다. 엔지니어에게는 여전히 가정에 의문을 제기하고 안전하지 않은 동작을 식별할 정도의 지식이 필요하다. AI가 코딩 수고를 줄일수록 암묵적 업무 지식을 근거가 있고 테스트 가능한 명세로 바꾸는 역량이 더 희소해질 수 있다. 목표는 영지식이 아니라 필요한 최소한의 지식이다.

[zk]: https://doi.org/10.1137/0218012 "Shafi Goldwasser, Silvio Micali and Charles Rackoff, The Knowledge Complexity of Interactive Proof Systems (February 1989)"
[nasa]: https://www.nasa.gov/reference/2-4-distinctions-between-product-verification-and-product-validation/ "NASA Systems Engineering Handbook, Section 2.4: Distinctions between Product Verification and Product Validation"
