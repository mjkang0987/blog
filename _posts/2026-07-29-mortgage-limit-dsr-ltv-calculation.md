---
layout: post
title: "주택담보대출 한도 계산법 — LTV·DSR 계산기로 내 한도 구하기 🏠"
date: 2026-07-29 07:00:00 +0900
lang: ko
permalink: /2026/07/29/mortgage-limit-dsr-ltv-calculation/
page_id: 2026-07-29-mortgage-limit-dsr-ltv-calculation
image: /assets/og/2026-07-29-mortgage-limit-dsr-ltv-calculation-ko.png
summary: "주택담보대출 한도는 LTV 한도·스트레스 DSR로 계산한 한도·정책상 상한 중 가장 작은 값으로 정해집니다. 아래 계산기에 연소득·집값을 넣어 내 한도를 바로 계산해 보세요."
description: "주택담보대출 한도를 정하는 LTV·DTI·DSR과 스트레스 DSR 계산법을 예시로 정리하고, 연소득·집값으로 한도를 바로 구하는 계산기를 넣었습니다."
categories: [부동산]
tags: [주택담보대출, 주담대한도, 주담대계산기, DSR, DSR계산, LTV, DTI, 스트레스DSR, 대출한도계산, 생애최초, 총부채원리금상환비율, 담보인정비율, 6·27대책, 내집마련, 대출규제]
---

주택담보대출 한도는 집값으로 계산한 LTV 한도, 소득과 부채로 계산한 DSR 한도, 지역·집값에 따른 정책상 상한을 함께 봐야 합니다. 스트레스 DSR은 별도의 한도가 아니라 DSR을 계산할 때 실제 대출금리보다 높은 심사금리를 쓰는 방식입니다. 아래 계산기는 일반 은행권 주택 구입 대출을 기준으로 세 값 중 가장 낮은 금액을 보여줍니다. 🏠

**핵심 요약 (TL;DR)**

- 주담대 한도 = LTV 한도, DSR 한도, 정책상 절대 상한 중 **가장 작은 값**으로 결정됩니다.
- DSR은 연간 원리금 상환액이 연소득에서 차지하는 비율로, 은행권 40%·제2금융권 50%가 상한입니다(총대출 1억원 초과 차주 대상).
- 스트레스 DSR은 금리 상승 가능성을 심사에 반영합니다. 적용 금리는 지역과 금리 유형에 따라 다릅니다.

## 🧮 내 주담대 한도 계산기

연소득, 집값, 주택이 있는 지역, 기존 대출, 금리와 만기를 넣으면 예상 한도가 나옵니다. **2026년 하반기 일반 은행권 신규 주택 구입용 변동금리 대출**의 예시입니다. 정책대출, 다주택자, 은행별 심사 및 경과규정은 반영하지 않습니다.

{% raw %}
<div class="dsr-calc" id="dsr-calc">
  <style>
    .dsr-calc { border: 1px solid #e2e2e2; border-radius: 12px; padding: 20px; margin: 8px 0 4px; background: #fafafa; }
    .dsr-calc .dsr-calc__grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 14px 18px; }
    .dsr-calc .dsr-calc__label { display: block; font-size: 13px; color: #555; margin-bottom: 4px; }
    .dsr-calc .dsr-calc__field { width: 100%; box-sizing: border-box; height: 38px; padding: 0 10px; border: 1px solid #ccc; border-radius: 8px; font-size: 15px; background: #fff; }
    .dsr-calc .dsr-calc__checks { display: flex; flex-wrap: wrap; gap: 18px; margin: 16px 0 4px; font-size: 14px; }
    .dsr-calc .dsr-calc__check { display: flex; align-items: center; gap: 8px; }
    .dsr-calc .dsr-calc__cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; margin-top: 18px; }
    .dsr-calc .dsr-calc__card { background: #fff; border: 1px solid #ececec; border-radius: 8px; padding: 14px; }
    .dsr-calc .dsr-calc__card-label { font-size: 13px; color: #666; }
    .dsr-calc .dsr-calc__card-value { font-size: 19px; font-weight: 600; margin-top: 4px; }
    .dsr-calc .dsr-calc__final { background: #eef4ff; border: 1px solid #cdddff; border-radius: 12px; padding: 16px 18px; margin-top: 14px; }
    .dsr-calc .dsr-calc__final-label { font-size: 13px; color: #1b4fa0; }
    .dsr-calc .dsr-calc__final-value { font-size: 26px; font-weight: 700; color: #1b4fa0; margin-top: 2px; }
    .dsr-calc .dsr-calc__note { font-size: 12px; color: #888; margin-top: 12px; line-height: 1.6; }
  </style>

  <div class="dsr-calc__grid">
    <div>
      <label class="dsr-calc__label" for="dsr-income">연소득 (만원)</label>
      <input class="dsr-calc__field" type="number" id="dsr-income" value="6000" min="0" step="100">
    </div>
    <div>
      <label class="dsr-calc__label" for="dsr-price">주택가격 (만원)</label>
      <input class="dsr-calc__field" type="number" id="dsr-price" value="50000" min="0" step="1000">
    </div>
    <div>
      <label class="dsr-calc__label" for="dsr-region">지역</label>
      <select class="dsr-calc__field" id="dsr-region">
        <option value="reg">규제지역(수도권 여부 무관)</option>
        <option value="capital">수도권 비규제지역</option>
        <option value="local" selected>비수도권 비규제지역</option>
      </select>
    </div>
    <div>
      <label class="dsr-calc__label" for="dsr-existing">기존 대출 연 원리금 (만원)</label>
      <input class="dsr-calc__field" type="number" id="dsr-existing" value="0" min="0" step="10">
    </div>
    <div>
      <label class="dsr-calc__label" for="dsr-rate">대출 금리 (%)</label>
      <input class="dsr-calc__field" type="number" id="dsr-rate" value="4.5" min="0" step="0.1">
    </div>
    <div>
      <label class="dsr-calc__label" for="dsr-term">만기 (년)</label>
      <input class="dsr-calc__field" type="number" id="dsr-term" value="30" min="1" max="50" step="1">
    </div>
  </div>

  <div class="dsr-calc__checks">
    <label class="dsr-calc__check" for="dsr-first"><input type="checkbox" id="dsr-first"> 생애최초 구입</label>
    <label class="dsr-calc__check" for="dsr-stress"><input type="checkbox" id="dsr-stress" checked> 스트레스 DSR 적용</label>
  </div>

  <div class="dsr-calc__cards">
    <div class="dsr-calc__card">
      <div class="dsr-calc__card-label">LTV 상한 <span id="dsr-ltvpct"></span></div>
      <div class="dsr-calc__card-value" id="dsr-ltvout">–</div>
    </div>
    <div class="dsr-calc__card">
      <div class="dsr-calc__card-label">DSR 상한 <span id="dsr-stresspct"></span></div>
      <div class="dsr-calc__card-value" id="dsr-dsrout">–</div>
    </div>
    <div class="dsr-calc__card">
      <div class="dsr-calc__card-label">정책상 대출 상한</div>
      <div class="dsr-calc__card-value" id="dsr-capout">–</div>
    </div>
  </div>

  <div class="dsr-calc__final" aria-live="polite">
    <div class="dsr-calc__final-label">예상 대출 한도 <span id="dsr-bindtag"></span></div>
    <div class="dsr-calc__final-value" id="dsr-finalout">–</div>
  </div>

  <p class="dsr-calc__note">2026년 하반기 변동형 예시 기준입니다. 은행권 DSR 40%, 원리금균등 상환을 가정합니다. 수도권·규제지역은 만기를 최대 30년으로 계산합니다. 비수도권 비규제지역에서 2027년 이후 실행하는 대출은 최신 스트레스 금리를 확인하세요. 실제 대출 가능 여부와 한도는 금융기관에서 확인해야 합니다.</p>

  <script>
  (function(){
    var el = function(id){ return document.getElementById(id); };
    var won = function(manwon){
      var v = Math.max(0, Math.round(manwon));
      var eok = Math.floor(v / 10000);
      var man = v % 10000;
      if(eok > 0 && man > 0){ return eok + "억 " + man.toLocaleString() + "만원"; }
      if(eok > 0){ return eok + "억원"; }
      return man.toLocaleString() + "만원";
    };
    function calc(){
      var income = +el("dsr-income").value || 0;
      var price = +el("dsr-price").value || 0;
      var region = el("dsr-region").value;
      var reg = region === "reg";
      var capApplies = reg || region === "capital";
      var existing = +el("dsr-existing").value || 0;
      var rate = +el("dsr-rate").value || 0;
      var termInput = el("dsr-term");
      termInput.max = capApplies ? 30 : 50;
      var term = Math.max(1, Math.min(+termInput.value || 1, +termInput.max));
      if (+termInput.value > term) termInput.value = term;
      var first = el("dsr-first").checked;
      var useStress = el("dsr-stress").checked;
      var ltvPct = first ? (capApplies ? 70 : 80) : (reg ? 40 : 70);
      var stressAdd = useStress ? (capApplies ? 3.0 : 0.75) : 0;
      el("dsr-ltvpct").textContent = "(" + ltvPct + "%)";
      el("dsr-stresspct").textContent = useStress ? ("+" + stressAdd.toLocaleString("ko-KR", { minimumFractionDigits: 1, maximumFractionDigits: 2 }) + "%p") : "(미적용)";
      var ltvCap = price * ltvPct / 100;
      var allowedAnnual = income * 0.4 - existing;
      var dsrCap = 0;
      if(allowedAnnual > 0){
        var monthly = allowedAnnual / 12;
        var i = (rate + stressAdd) / 100 / 12;
        var n = term * 12;
        dsrCap = i > 0 ? monthly * (1 - Math.pow(1 + i, -n)) / i : monthly * n;
      }
      var policyCap = price <= 150000 ? 60000 : price <= 250000 ? 40000 : 20000;
      el("dsr-ltvout").textContent = won(ltvCap);
      el("dsr-dsrout").textContent = allowedAnnual > 0 ? won(dsrCap) : "0원 (기존 대출 과다)";
      el("dsr-capout").textContent = capApplies ? won(policyCap) : "해당 없음";
      var caps = [{ n: "LTV", v: ltvCap }, { n: "DSR", v: dsrCap }];
      if(capApplies){ caps.push({ n: "정책상 상한", v: policyCap }); }
      var bind = caps.reduce(function(a, b){ return b.v < a.v ? b : a; });
      el("dsr-finalout").textContent = won(bind.v);
      el("dsr-bindtag").textContent = "· " + bind.n + "에서 결정";
    }
    var ids = ["dsr-income","dsr-price","dsr-region","dsr-existing","dsr-rate","dsr-term","dsr-first","dsr-stress"];
    ids.forEach(function(id){
      var node = el(id);
      node.addEventListener("input", calc);
      node.addEventListener("change", calc);
    });
    calc();
  })();
  </script>
</div>
{% endraw %}

계산기가 뽑아 주는 숫자가 어떻게 나오는지, 세 관문을 하나씩 손으로 따져 보겠습니다.

## LTV — 집값이 정하는 한도

LTV(담보인정비율)는 집값 대비 얼마까지 빌려주느냐를 정하는 비율입니다. 집값에 LTV 비율을 곱하면 그 관문에서의 한도가 나옵니다. 예를 들어 LTV 70%가 적용되고 집값이 5억원이면, LTV 기준 한도는 3억5,000만원입니다.

아래는 일반 은행권 주택 구입용 대출의 기본 LTV입니다. 1주택자는 기존 주택 처분 조건을 충족하는 경우를 뜻합니다.

| 구분 | 규제지역 | 수도권 비규제지역 | 비수도권 비규제지역 |
| --- | --- | --- | --- |
| 무주택·처분조건부 1주택 | 40% | 70% | 70% |
| 생애최초 구입 | 70% | 70% | 80% |

수도권·규제지역의 주택 구입용 주담대는 LTV와 별도로 집값(시가)에 따른 최대한도를 적용합니다. 정책대출·중도금대출 등은 별도 기준이 적용될 수 있습니다.

| 주택 시가 | 대출 상한 |
| --- | --- |
| 15억 원 이하 | 6억 원 |
| 15억 원 초과~25억 원 이하 | 4억 원 |
| 25억 원 초과 | 2억 원 |

## DSR — 소득이 정하는 한도

DSR(총부채원리금상환비율)은 1년 동안 갚아야 할 모든 대출 원리금이 연소득에서 차지하는 비율입니다. 여기에는 이번에 새로 받는 주담대뿐 아니라 기존 주담대, 신용대출, 자동차 할부까지 모두 포함됩니다. 공식은 다음과 같습니다.

DSR(%) = (모든 대출의 연간 원리금 상환액 합계 ÷ 연소득) × 100

규제 상한은 업권별로 다릅니다. 총대출액이 1억원을 넘는 차주에게 적용됩니다.

| 업권 | DSR 상한 |
| --- | --- |
| 은행권(1금융) | 40% |
| 제2금융권(보험·저축은행 등) | 50% |

연소득 6,000만원인 사람이 은행에서 받는다면, 1년에 갚을 수 있는 원리금 상한은 6,000만원 × 40% = 2,400만원, 월로 나누면 약 200만원입니다. 이 월 상환액을 대출로 환산하면 DSR 관문에서의 한도가 나옵니다. 정책대출은 상품별 별도 심사 기준을 확인해야 합니다.

## DTI는 DSR과 무엇이 다른가

DTI(총부채상환비율)는 DSR의 '완화판'이라고 보면 이해가 쉽습니다. 계산에 넣는 빚의 범위가 다르기 때문입니다. DTI는 이번에 받는 주담대의 원리금은 그대로 넣되, 기존에 있던 다른 대출은 '이자'만 반영합니다. 반면 DSR은 기존 대출의 원금까지 전부 더합니다. 같은 사람이라도 DSR로 계산하면 갚아야 할 금액이 더 크게 잡히고, 그만큼 한도는 더 줄어듭니다.

| 지표 | 기존 대출 반영 방식 | 성격 |
| --- | --- | --- |
| DTI | 원리금 중 이자만 반영 | 상대적으로 느슨 |
| DSR | 원금·이자 모두 반영 | 더 엄격(현행 핵심 규제) |

규제지역에서는 DTI 40~50%, 비규제지역에서는 60%가 기준으로 함께 쓰이지만, 총대출 1억원을 넘는 대부분의 주담대에서는 DSR 40%가 더 낮은 한도를 만들어 냅니다. 그래서 실무에서 최종 한도를 좌우하는 건 DTI가 아니라 DSR인 경우가 많습니다.

## 스트레스 DSR — 한도를 한 번 더 깎는 장치

스트레스 DSR은 지금 금리가 아니라 '앞으로 금리가 오를 수 있는 폭'을 미리 얹어 심사하는 제도입니다. 변동금리를 쓰다가 금리가 뛰면 상환 부담이 커지므로, 심사 단계에서 가산금리(스트레스 금리)를 더해 한도를 보수적으로 잡습니다.

2026년 하반기 일반 변동형 주담대 예시에서 계산기는 수도권·규제지역에 **3.0%p**, 비수도권 비규제지역에 **0.75%p**를 더합니다. 지방의 2단계 적용은 금융위원회 행정지도 기준으로 **2026년 12월 31일까지**입니다. 혼합형·주기형은 고정기간 등에 따라 반영 비율이 달라져 별도 확인이 필요합니다.

## 실전 계산 — 세 관문을 함께 통과시키기

비수도권 비규제지역에서 일반 무주택자가 5억 원 주택을 산다고 가정해 보겠습니다. 연소득 6,000만 원, 기존 대출 없음, 30년 만기 원리금균등 상환, 변동금리 연 4.5%입니다. 지방 예시 스트레스 금리 0.75%p를 더하면 심사금리는 5.25%입니다.

| 관문 | 계산 | 한도 |
| --- | --- | --- |
| DSR | 월 상환여력 200만 원, 심사금리 5.25%, 30년 | 약 3억 6,200만 원 |
| LTV | 집값 5억 원 × 70% | 3억 5,000만 원 |
| 정책상 상한 | 수도권·규제지역 밖 | 해당 없음 |

이 예시에선 LTV 한도가 가장 낮아 계산 결과는 **3억 5,000만 원**입니다. 스트레스 금리를 끄면 DSR로 계산한 금액은 약 3억 9,500만 원으로 늘지만, LTV가 그대로라 최종 추정치는 바뀌지 않습니다.

## 한도를 늘리려면 어디를 손봐야 하나

한도를 결정하는 건 결국 셋 중 가장 좁은 관문이므로, 그 관문을 넓히는 게 순서입니다. DSR이 걸린다면 허용되는 범위에서 만기를 늘려 연간 원리금을 낮추거나, 신용대출·할부 같은 기존 대출을 먼저 정리해 여유를 확보하는 방법이 있습니다. 금리 유형도 영향을 줍니다. 스트레스 금리는 변동금리에 더 무겁게 붙으므로, 고정금리나 혼합형을 택하면 심사금리 부담이 줄어드는 경우가 있습니다. LTV가 걸린다면 자기자본을 더 확보하거나, 생애최초 요건을 갖춰 더 높은 비율을 적용받는 길을 살펴볼 수 있습니다.

## 총평

주담대 한도를 물어보는 사람 대부분은 "집값의 몇 %"만 생각하지만, 실제로는 LTV 한도, 스트레스 금리를 반영한 DSR 한도, 정책상 상한을 함께 봐야 합니다. 특히 스트레스 DSR 3단계가 자리 잡은 뒤로는 소득 관문(DSR)이 한도를 좌우하는 경우가 부쩍 늘었습니다. 본인의 연소득과 기존 대출, 사려는 집의 지역과 가격을 위 계산기와 순서대로 각각 계산해 보면, 은행에 가기 전에 대략적인 한도를 스스로 가늠할 수 있습니다. 규제 비율과 스트레스 금리는 정책에 따라 조정되므로, 실제 실행 직전에는 최신 기준을 다시 확인하는 것이 좋습니다.

※ 본 글은 정보 제공 목적이며 투자 조언이 아닙니다.

**출처**

- [금융위원회: 주택시장 안정화 대책 주요 정책 문답](https://www.fsc.go.kr/po020201/85518?curPage=1)
- [금융위원회: 가계대출 관리 기준](https://www.fsc.go.kr/no040101?cnId=3374)
- [금융위원회: 6·27 가계부채 관리 강화 방안](https://www.fsc.go.kr/no010101/84824)
- [금융위원회: 2026년 하반기 스트레스 DSR 행정지도](https://better.fsc.go.kr/fsc_new/status/adminMap/OpertnDetail.do?muGpNo=60&muNo=145&postNo=4215&stNo=11)
- [금융위원회: 지방 주담대 적용 기간과 범위](https://better.fsc.go.kr/fsc_new/status/adminMap/PrvntcDetail.do?muNo=144&postNo=5349&stNo=11)

- [스트레스 DSR 3단계 시행, 대출 한도 얼만큼 줄었을까? (KB의 생각)](https://kbthink.com/loan/borrow-guide/stressdsr.html)
- [스트레스 DSR 3단계 시행 안내 (토스뱅크)](https://www.tossbank.com/articles/stressdsr3)
- [3단계 스트레스 DSR 7월부터 시행 (대한민국 정책브리핑)](https://www.korea.kr/multi/visualNewsView.do?newsId=148943522)
- [6.27 부동산 대책에 7월 DSR까지, 내 대출 한도 어떤 변화가 생길까요? (토스피드)](https://toss.im/tossfeed/article/tossmoment-14)
- [주택담보대출 LTV·DTI·DSR 뜻과 계산방법 (창원특례신문)](https://www.cwtr.co.kr/news/articleView.html?idxno=16741)
- [규제지역 비켜간 생애최초…대출한도 2.5배 차이 (한국경제)](https://www.hankyung.com/article/2025111448861)
