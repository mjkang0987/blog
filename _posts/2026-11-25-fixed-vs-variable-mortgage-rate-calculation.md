---
layout: post
title: "고정금리 변동금리 주담대 비교 계산법, 손익분기점과 스트레스 DSR 한도 차이 🏠"
date: 2026-11-25 07:00:00 +0900
lang: ko
permalink: /2026/11/25/fixed-vs-variable-mortgage-rate-calculation/
page_id: 2026-11-25-fixed-vs-variable-mortgage-rate-calculation
image: /assets/og/2026-11-25-fixed-vs-variable-mortgage-rate-calculation-ko.png
summary: "주담대 고정금리와 변동금리의 선택은 현재 금리 차이가 아니라 고정기간 동안 변동금리의 평균이 얼마가 될지로 판단합니다. 3억 원·30년·원리금균등 기준 고정 4.5%, 변동 4.3%라면 변동금리가 연 0.09%p만 올라도 5년 이자는 고정이 적습니다. 코픽스 구조, 손익분기점 계산법, 수도권 스트레스 DSR에 따른 변동형·혼합형·주기형 한도 차이를 계산기와 함께 정리했습니다."
description: "고정금리와 변동금리 주담대 중 무엇이 유리한지 손익분기점 계산법과 계산기로 정리했습니다. 코픽스 구조와 스트레스 DSR에 따른 한도 차이도 확인하세요."
categories: [부동산]
tags: [고정금리, 변동금리, 주담대금리비교, 혼합형주담대, 주기형주담대, 코픽스, COFIX, 손익분기점, 스트레스DSR, 주택담보대출, 원리금균등, 대출이자계산기, 주담대갈아타기]
---

주택담보대출을 고정금리로 받을지 변동금리로 받을지는 결국 **"앞으로 몇 년 동안 금리가 얼마나 움직일까"**에 대한 내 판단을 숫자로 바꾸는 일입니다. 지금 두 금리 차이가 0.2%p라면, 변동금리가 해마다 0.1%p 남짓만 올라도 5년 누적 이자는 고정금리 쪽이 적어집니다. 아래에서 손익분기점을 계산하는 방법과 대출 한도까지 달라지는 스트레스 DSR 효과를 함께 정리했습니다. 🏠

**TL;DR**
- 고정·변동 선택은 '현재 금리 차이'가 아니라 '고정기간 동안 변동금리가 평균 얼마나 오를지'로 판단합니다.
- 3억 원·30년·원리금균등 기준으로 고정 4.5% 대 변동 4.3%라면, 변동금리가 연 0.09%p 정도만 올라도 5년 이자는 고정이 유리해집니다.
- 수도권·규제지역 주담대는 변동형일수록 스트레스 금리가 크게 붙어 한도가 줄어듭니다. 금리뿐 아니라 한도까지 같이 비교해야 합니다.

## 고정금리·혼합형·주기형·변동금리, 무엇이 다른가 📌

은행 창구에서 '고정금리'라고 부르는 상품은 대부분 30년 내내 금리가 고정되는 순수 고정형이 아닙니다. 실제로는 다음 네 가지 가운데 하나입니다.

| 구분 | 금리가 정해지는 방식 | 금리 변동 시점 | 주로 연동되는 지표 |
|---|---|---|---|
| 변동형 | 기준금리 + 가산금리 | 보통 6개월(또는 12개월)마다 | 코픽스(COFIX), 은행채 단기물 |
| 혼합형 | 처음 일정 기간(주로 5년) 고정 후 변동 전환 | 고정기간 종료 후 6개월마다 | 은행채 5년물 → 이후 코픽스 등 |
| 주기형 | 일정 주기(주로 5년)마다 금리 재산정 | 5년마다 | 은행채 5년물 등 |
| 순수 고정형 | 만기까지 한 금리 | 변동 없음 | 정책모기지 등 일부 상품 |

변동형 금리는 기준금리에 가산금리를 더해 정해집니다. 기준금리 자리에 가장 많이 쓰이는 것이 은행연합회가 매달 발표하는 **코픽스(COFIX, 자금조달비용지수)**입니다. 코픽스는 국내 8개 은행이 예·적금, 은행채 등으로 조달한 자금의 가중평균금리이며 신규취급액 기준·잔액 기준·신잔액 기준 세 가지가 함께 나옵니다. 신규취급액 기준은 그달 새로 조달한 자금만 반영해 시장금리 변화가 빨리 나타나고 잔액·신잔액 기준은 이미 조달해 둔 자금까지 평균을 내서 천천히 움직입니다.

혼합형·주기형의 고정금리는 주로 은행채 5년물 금리를 따라갑니다. 그래서 단기금리와 장기금리가 다르게 움직이면 고정과 변동의 금리 차이도 수시로 벌어지고 좁혀집니다.

## 최근 금리 수준, 변동금리가 더 높아진 이유 📈

2026년 가을에는 코픽스가 두 달 연속 크게 올랐습니다. 은행연합회 발표 기준 수치는 다음과 같습니다.

| 기준 | 2026년 9월 | 2026년 10월 | 전월 대비 |
|---|---|---|---|
| 신규취급액 기준 | 3.43% | 3.62% | +0.19%p |
| 잔액 기준 | 3.15% | 3.26% | +0.11%p |
| 신잔액 기준 | 2.79% | 2.93% | +0.14%p |

10월 신규취급액 기준 3.62%는 2024년 2월 이후 가장 높은 수준입니다. 이 수치가 반영되면서 11월 17일부터 KB국민은행의 신규 코픽스 연동 6개월 변동형 주담대 금리는 연 4.85~6.25%, 우리은행 변동형은 연 5.04~6.24%로 올랐습니다.

세계일보 보도에 따르면 같은 시점(11월 17일) 5대 시중은행의 변동형(6개월) 금리 상단은 6.51%로, 5년 고정(주기형·혼합형) 상단 6.40%보다 0.11%p 높았습니다. 통상 고정형이 더 비싼 것과 반대인 '역전'입니다. 같은 보도는 은행채 6개월물이 오르는 동안 5년물은 오히려 내려간 점을 원인으로 들었습니다. 다만 은행별로는 신한·하나처럼 변동형이 여전히 조금 낮은 곳도 있어 실제 비교는 본인이 받을 수 있는 금리로 해야 합니다.

이런 수치는 매달 바뀝니다. 이 글에서 다루려는 것은 특정 시점의 금리가 아니라 금리 조합별로 손익을 따지는 계산 방법입니다.

## 손익분기점 계산법, 핵심은 '평균 금리' 🧮

고정과 변동을 비교할 때 흔히 하는 실수가 오늘 금리만 보는 것입니다. 변동금리는 6개월마다 바뀌기 때문에, 비교 대상은 **고정기간 동안 변동금리의 평균**입니다.

원리금균등 상환에서 매달 내는 금액은 다음 공식으로 구합니다.

> **월 상환액 = 대출잔액 × 월이율 ÷ (1 − (1 + 월이율)^−남은개월수)**

변동형은 금리가 바뀔 때마다 그 시점의 잔액과 남은 기간으로 이 공식을 다시 계산합니다. 고정형은 고정기간 내내 같은 금액을 냅니다. 고정기간(예: 5년) 동안 낸 이자를 각각 더하면 어느 쪽이 유리했는지 나옵니다.

손익분기점은 "변동금리가 해마다 몇 %p씩 오르면 두 쪽 이자가 같아지는가"로 잡으면 이해하기 쉽습니다. 이 값보다 금리가 더 오를 것 같으면 고정, 덜 오르거나 내릴 것 같으면 변동이 유리합니다.

대략적인 감은 이렇게 잡으면 됩니다. 고정기간 동안 변동금리 평균이 고정금리와 같아지면 이자도 거의 같습니다. 출발 금리 차이가 0.2%p이고 고정기간이 5년이라면, 5년 평균으로 0.2%p가 올라야 하므로 매년 0.1%p 안팎이 기준선이 됩니다.

## 계산 예시: 3억 원·30년·5년 비교 💰

조건은 다음과 같이 가정했습니다. 실제 금리는 사람마다 다르므로 숫자는 계산 방법을 보여 주기 위한 예시입니다.

- 대출금 3억 원, 만기 30년, 원리금균등 상환
- 혼합형: 5년간 연 4.5% 고정
- 변동형: 연 4.3%에서 출발, 6개월마다 재산정
- 비교 기간: 혼합형의 고정기간인 5년

첫 달 상환액은 혼합형이 약 152만 원, 변동형이 약 148만 원으로 변동형이 월 3만 5천 원가량 적습니다. 5년 동안 고정형이 내는 이자는 약 6,468만 원입니다. 변동형은 금리 흐름에 따라 이렇게 달라집니다.

| 변동금리 흐름(연간) | 5년 차 변동금리 | 5년 이자 합계(변동) | 고정 대비 |
|---|---|---|---|
| 연 0.25%p 하락 | 3.175% | 약 5,365만 원 | 약 1,103만 원 적음 |
| 변화 없음 | 4.3% | 약 6,171만 원 | 약 296만 원 적음 |
| 연 0.25%p 상승 | 5.425% | 약 6,983만 원 | 약 516만 원 많음 |
| 연 0.5%p 상승 | 6.55% | 약 7,800만 원 | 약 1,333만 원 많음 |

이 조건의 손익분기점은 **연 약 0.09%p 상승**입니다. 변동금리가 5년 동안 해마다 0.09%p 넘게 오른다고 보면 혼합형이, 그보다 덜 오르거나 내릴 것으로 보면 변동형이 이자를 덜 냅니다. 출발 금리 차이가 0.2%p로 작으면 손익분기점도 낮아져 금리가 조금만 올라도 고정 쪽으로 기웁니다.

반대로 변동형이 출발 금리에서 0.5%p 이상 싸다면 손익분기점은 그만큼 올라갑니다. 아래 계산기에 본인의 금리를 넣으면 손익분기점이 바로 나옵니다.

## 고정·변동 금리 비교 계산기 🔢

본인의 대출금과 두 금리, 변동금리가 해마다 얼마나 움직일지 넣으면 고정기간 동안의 이자 합계와 손익분기점이 나옵니다.

{% raw %}
<style>
  .fvc { border: 1px solid #d9dde3; border-radius: 12px; padding: 18px; margin: 18px 0; background: #fafbfc; color: #1f2328; }
  .fvc .fvc__grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 12px; }
  .fvc .fvc__label { display: block; font-size: 14px; font-weight: 600; margin-bottom: 4px; }
  .fvc .fvc__field { width: 100%; box-sizing: border-box; height: 38px; padding: 0 10px; border: 1px solid #c4c9d0; border-radius: 8px; font-size: 15px; background: #fff; color: #1f2328; }
  .fvc .fvc__btn { margin-top: 14px; height: 40px; padding: 0 18px; border: 0; border-radius: 8px; background: #2f6feb; color: #fff; font-size: 15px; font-weight: 600; cursor: pointer; }
  .fvc .fvc__btn:focus-visible, .fvc .fvc__field:focus-visible { outline: 3px solid #f0a500; outline-offset: 2px; }
  .fvc .fvc__result { margin-top: 16px; display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 10px; }
  .fvc .fvc__card { border-radius: 10px; padding: 12px; background: #fff; border: 1px solid #e3e6ea; }
  .fvc .fvc__card-label { font-size: 13px; color: #57606a; }
  .fvc .fvc__card-value { font-size: 19px; font-weight: 700; margin-top: 4px; }
  .fvc .fvc__verdict { margin-top: 12px; font-weight: 600; }
  .fvc .fvc__note { margin-top: 10px; font-size: 12.5px; color: #57606a; line-height: 1.5; }
</style>
<form class="fvc" id="fvc-form" aria-labelledby="fvc-title" novalidate>
  <p class="fvc__card-label" id="fvc-title">고정(혼합형) vs 변동 주담대 이자 비교</p>
  <div class="fvc__grid">
    <div><label class="fvc__label" for="fvc-amount">대출금 (만원)</label><input class="fvc__field" type="number" id="fvc-amount" value="30000" min="100" step="100" inputmode="numeric"></div>
    <div><label class="fvc__label" for="fvc-term">만기 (년)</label><input class="fvc__field" type="number" id="fvc-term" value="30" min="1" max="50" step="1"></div>
    <div><label class="fvc__label" for="fvc-fixed">고정(혼합형) 금리 (연 %)</label><input class="fvc__field" type="number" id="fvc-fixed" value="4.5" min="0" step="0.01"></div>
    <div><label class="fvc__label" for="fvc-period">고정기간 = 비교기간 (년)</label><input class="fvc__field" type="number" id="fvc-period" value="5" min="1" max="30" step="1"></div>
    <div><label class="fvc__label" for="fvc-var">변동 시작 금리 (연 %)</label><input class="fvc__field" type="number" id="fvc-var" value="4.3" min="0" step="0.01"></div>
    <div><label class="fvc__label" for="fvc-delta">변동금리 연간 변화 (%p, 하락은 −)</label><input class="fvc__field" type="number" id="fvc-delta" value="0.25" step="0.05"></div>
    <div><label class="fvc__label" for="fvc-cycle">변동 재산정 주기</label>
      <select class="fvc__field" id="fvc-cycle"><option value="6" selected>6개월</option><option value="12">12개월</option></select></div>
  </div>
  <button class="fvc__btn" type="submit">계산하기</button>
  <div class="fvc__result" aria-live="polite">
    <div class="fvc__card"><div class="fvc__card-label">고정 이자 합계</div><div class="fvc__card-value" id="fvc-out-fixed">-</div></div>
    <div class="fvc__card"><div class="fvc__card-label">변동 이자 합계</div><div class="fvc__card-value" id="fvc-out-var">-</div></div>
    <div class="fvc__card"><div class="fvc__card-label">첫 달 상환액 (고정 / 변동)</div><div class="fvc__card-value" id="fvc-out-pay">-</div></div>
    <div class="fvc__card"><div class="fvc__card-label">손익분기 연간 변화</div><div class="fvc__card-value" id="fvc-out-be">-</div></div>
  </div>
  <p class="fvc__verdict" id="fvc-out-verdict" aria-live="polite"></p>
  <p class="fvc__note">원리금균등 상환을 가정하고, 변동형은 재산정 주기마다 금리가 '연간 변화 × 주기' 만큼 바뀌며 그 시점 잔액·잔여기간으로 상환액을 다시 계산합니다(금리 하한 0%). 실제 금리 산정, 우대금리, 중도상환수수료, 스트레스 DSR 한도는 반영하지 않은 추정치이며 원 단위에서 반올림했습니다.</p>
</form>
<script>
(function(){
  function el(id){ return document.getElementById(id); }
  function num(id){ var v = parseFloat(el(id).value); return isNaN(v) ? 0 : v; }
  function sim(P, years, rate0, delta, period, cycle){
    var B = P, M = years * 12, total = 0, r = rate0, pay = 0, first = 0, n = Math.min(period * 12, M);
    for (var m = 0; m < n; m++){
      if (m % cycle === 0){
        if (m > 0){ r = Math.max(0, r + delta * cycle / 12); }
        var mr = r / 1200, left = M - m;
        pay = mr > 0 ? B * mr / (1 - Math.pow(1 + mr, -left)) : B / left;
        if (m === 0){ first = pay; }
      }
      var interest = B * r / 1200;
      total += interest; B -= (pay - interest);
    }
    return { total: total, first: first };
  }
  function won(v){
    var x = Math.round(v), sign = x < 0 ? "−" : "";
    x = Math.abs(x);
    if (x >= 10000){ return sign + Math.round(x / 10000).toLocaleString("ko-KR") + "만 원"; }
    return sign + x.toLocaleString("ko-KR") + "원";
  }
  function run(){
    var P = num("fvc-amount") * 10000, years = Math.max(1, Math.round(num("fvc-term")));
    var fixed = num("fvc-fixed"), period = Math.max(1, Math.round(num("fvc-period")));
    var v0 = num("fvc-var"), delta = num("fvc-delta"), cycle = parseInt(el("fvc-cycle").value, 10);
    if (P <= 0){ el("fvc-out-verdict").textContent = "대출금을 입력해 주세요."; return; }
    period = Math.min(period, years);
    var f = sim(P, years, fixed, 0, period, years * 12);
    var v = sim(P, years, v0, delta, period, cycle);
    el("fvc-out-fixed").textContent = won(f.total);
    el("fvc-out-var").textContent = won(v.total);
    el("fvc-out-pay").textContent = won(f.first) + " / " + won(v.first);
    var lo = -5, hi = 5;
    for (var i = 0; i < 60; i++){
      var mid = (lo + hi) / 2;
      if (sim(P, years, v0, mid, period, cycle).total < f.total){ lo = mid; } else { hi = mid; }
    }
    var be = Math.round(((lo + hi) / 2) * 100) / 100;
    el("fvc-out-be").textContent = (be > 0 ? "+" : "") + be.toFixed(2) + "%p/년";
    var diff = v.total - f.total;
    var msg = period + "년 동안 ";
    if (Math.abs(diff) < 10000){ msg += "두 방식의 이자가 거의 같습니다."; }
    else if (diff > 0){ msg += "고정(혼합형)이 이자를 약 " + won(diff) + " 덜 냅니다."; }
    else { msg += "변동형이 이자를 약 " + won(-diff) + " 덜 냅니다."; }
    msg += " 변동금리가 연 " + be.toFixed(2) + "%p보다 더 오를 것으로 보면 고정이, 덜 오를 것으로 보면 변동이 유리합니다.";
    el("fvc-out-verdict").textContent = msg;
  }
  el("fvc-form").addEventListener("submit", function(e){ e.preventDefault(); run(); });
  run();
})();
</script>
{% endraw %}

## 대출 한도도 달라진다, 스트레스 DSR 효과 ⚠️

금리 유형은 이자뿐 아니라 **받을 수 있는 한도**도 바꿉니다. 스트레스 DSR은 실제 금리에 스트레스 금리를 더한 심사금리로 DSR을 계산하는 제도입니다. 3단계 스트레스 DSR은 2025년 7월 1일부터 시행됐고 기본 스트레스 금리는 1.5%였습니다. 이어 2025년 10월 16일부터 수도권·규제지역 주담대는 스트레스 금리 하한이 3.0%로 올라갔습니다.

이때 스트레스 금리는 대출 유형마다 다르게 반영됩니다. 변동형은 100%가 붙고 고정기간이 길거나 금리 변동 주기가 긴 혼합형·주기형은 반영 비율이 낮습니다. 그래서 같은 소득이라도 변동형의 한도가 가장 적게 나옵니다. 금융위원회 설명과 언론 시뮬레이션(연 4.0%, 30년, 원리금균등, 다른 대출 없음)에서 나온 수도권 한도 변화는 다음과 같습니다.

| 연소득 5,000만 원 기준 | 스트레스 금리 1.5% | 스트레스 금리 3.0% | 감소율 |
|---|---|---|---|
| 변동형 | 2억 9,400만 원 | 2억 5,100만 원 | 14.7% |
| 혼합형(5년) | 3억 400만 원 | 2억 6,600만 원 | 12.2% |
| 주기형(5년) | 3억 2,500만 원 | 3억 400만 원 | 6.6% |

금융위원회는 차주별 한도가 6.6~14.7% 정도 줄어든다고 설명했습니다. 같은 조건에서 변동형과 주기형의 한도 차이는 5,000만 원 넘게 벌어집니다. 한도가 빠듯한 실수요자라면 금리가 조금 높더라도 주기형·혼합형을 골라야 원하는 금액을 받을 수 있습니다. 지방 주담대의 스트레스 금리는 수도권과 다르게 적용되므로 취급 은행에서 확인하는 것이 좋습니다.

## 실전 체크리스트 ✅

- **비교 기간을 맞춥니다.** 혼합형 5년이면 변동형도 5년 이자로 비교합니다. 5년 뒤에는 혼합형도 변동으로 바뀝니다.
- **중도상환 계획을 봅니다.** 몇 년 안에 갚거나 갈아탈 생각이라면 중도상환수수료(보통 3년 슬라이딩)를 비용에 넣습니다. 2025년 1월 개편 이후 은행권 주담대 요율은 낮아졌지만 0은 아닙니다.
- **월 상환액 여유를 확인합니다.** 변동형은 금리가 1%p 오르면 3억 원·30년 기준 월 상환액이 약 18만~19만 원 늘어납니다. 그 정도를 감당할 수 있는지 먼저 따져 봅니다.
- **한도를 같이 봅니다.** 수도권·규제지역이라면 변동형을 고르는 순간 한도가 줄 수 있습니다.
- **금리 역전은 일시적일 수 있습니다.** 장단기 금리차가 바뀌면 다시 고정형이 비싸질 수 있으니 실행 직전 금리로 다시 계산합니다.

## 총평 📝

고정과 변동의 선택은 '어느 쪽이 싸냐'보다 '내 전망과 감당할 수 있는 위험이 어디냐'의 문제입니다. 출발 금리 차이가 작을수록 손익분기점은 낮아지고 금리가 조금만 올라도 고정이 유리해집니다. 반대로 변동형이 크게 싸다면 금리가 웬만큼 올라도 변동이 버팁니다. 수도권·규제지역에서는 스트레스 DSR 때문에 고정기간이 긴 상품이 한도 면에서도 유리합니다. 계산기로 본인의 금리 조합을 넣어 보고 손익분기점과 한도를 함께 확인한 뒤 결정하시기 바랍니다.

※ 본 글은 정보 제공 목적이며 투자 조언이 아닙니다.

## 출처 📚

- [3단계 스트레스 DSR 시행방안 확정·발표 — 금융위원회(2025.5.20)](https://www.fsc.go.kr/edu/news/84634)
- [스트레스 금리 3%로 높아지면 대출한도 15% 줄어든다 — SBS Biz(2025.10.15)](https://biz.sbs.co.kr/amp/article/20000265301)
- [스트레스 금리로 대출한도 15% 축소 — 머니투데이(2025.10.15)](https://www.mt.co.kr/finance/2025/10/15/2025101510083635423)
- [9월 코픽스 상승과 주담대 변동금리 — 비즈니스워치(2026.10.18)](https://news.bizwatch.co.kr/article/finance/2026/10/16/0001)
- [속타는 영끌족…주담대 변동금리 6%대로 뛰었다 — SBS Biz(2026.10.16)](https://biz.sbs.co.kr/amp/article/20000340382)
- [신규 코픽스 2년 8개월 만에 최고 — 아이뉴스24(2026.11.16)](https://inews24.com/view/2026768)
- [신규 코픽스 2년 8개월 만에 최고 — 스페셜타임스(2026.11.16)](https://www.specialtimes.co.kr/news/articleView.html?idxno=486096)
- [주담대 변동금리, 고정형과 역전 — 세계일보(2026.11.17)](https://www.segye.com/newsView/20261117515501)
