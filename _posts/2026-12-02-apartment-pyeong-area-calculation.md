---
layout: post
title: "아파트 평수 계산법, 전용면적·공급면적·계약면적 차이와 전용률 계산 🏠"
date: 2026-12-02 07:00:00 +0900
lang: ko
permalink: /2026/12/02/apartment-pyeong-area-calculation/
page_id: 2026-12-02-apartment-pyeong-area-calculation
image: /assets/og/2026-12-02-apartment-pyeong-area-calculation-ko.png
summary: "아파트 평수는 ㎡에 0.3025를 곱하면 나옵니다. 다만 '34평'이라는 말은 대개 공급면적 기준이라 전용 84㎡(약 25.4평)와 숫자가 다릅니다. 전용·주거공용·기타공용·공급·계약면적의 관계, 아파트와 오피스텔의 전용률 계산 방식, 3.3㎡당 가격을 어느 면적으로 나누는지에 따라 달라지는 평당가를 계산기와 함께 정리했습니다."
description: "아파트 평수 계산법과 전용면적·공급면적·계약면적 차이를 정리했습니다. 전용률 공식, 오피스텔 비교, 3.3㎡당 가격 계산까지 계산기로 바로 확인하세요."
categories: [부동산]
tags: [아파트평수계산, 평수계산법, 전용면적, 공급면적, 계약면적, 전용률, 평당가격, 제곱미터평환산, 국민평형, 84제곱미터, 오피스텔전용률, 서비스면적, 국민주택규모]
---

아파트 평수는 ㎡ 숫자에 **0.3025**를 곱하면 정확하게 나옵니다. 그런데 전용 84㎡는 약 25.4평인데도 시장에서는 이 집을 '34평'이라고 부릅니다. 앞의 숫자는 전용면적, 뒤의 숫자는 공급면적 기준이기 때문입니다. 어떤 면적을 쓰느냐에 따라 평수도 평당 가격도 크게 달라지니, 계산하기 전에 기준부터 정해 두는 편이 좋습니다. 🏠

**핵심 요약 (TL;DR)**
- 1평은 약 3.3058㎡이고, 1㎡는 0.3025평입니다. 전용 84㎡는 약 25.41평입니다.
- 공급면적은 전용면적에 계단·복도 같은 주거공용면적을 더한 값이고, 계약면적은 여기에 관리사무소·주차장 같은 기타공용면적까지 더한 값입니다.
- 같은 10억 원짜리 집이라도 공급면적으로 나누면 3.3㎡당 약 2,944만 원, 전용면적으로 나누면 약 3,890만 원입니다. 평당가를 비교할 때는 기준 면적부터 확인해야 합니다.

## ㎡를 평으로 바꾸는 공식 📐

1평은 정확히 400/121㎡, 약 3.305785㎡입니다. 거꾸로 1㎡는 121/400, 즉 0.3025평입니다. 계산식은 두 가지입니다.

- ㎡ → 평: 면적(㎡) × 0.3025 (또는 ÷ 3.3058)
- 평 → ㎡: 평수 × 3.3058

흔히 쓰는 "3.3으로 나누기"는 근사치입니다. 84㎡를 3.3으로 나누면 25.45평, 0.3025를 곱하면 25.41평이라 차이는 크지 않습니다. 다만 면적이 넓거나 평당 가격을 계산할 때는 작은 오차도 금액 차이로 커지니 0.3025를 쓰는 편이 정확합니다.

| 전용면적(㎡) | 전용 평 환산 | 공급면적 추정(전용률 75% 가정) | 공급 평 환산 |
|---|---|---|---|
| 39㎡ | 11.80평 | 52.00㎡ | 15.73평 |
| 49㎡ | 14.82평 | 65.33㎡ | 19.76평 |
| 59㎡ | 17.85평 | 78.67㎡ | 23.80평 |
| 74㎡ | 22.38평 | 98.67㎡ | 29.85평 |
| 84㎡ | 25.41평 | 112.00㎡ | 33.88평 |
| 99㎡ | 29.95평 | 132.00㎡ | 39.93평 |
| 114㎡ | 34.48평 | 152.00㎡ | 45.98평 |

오른쪽 두 열은 전용률을 75%로 가정해 거꾸로 계산한 값입니다. 실제 공급면적은 단지 설계마다 다르니 정확한 값은 입주자모집공고나 분양계약서에 적힌 공급면적으로 다시 계산하면 됩니다. 전용 84㎡를 왜 '34평'이라고 부르는지도 이 표에 드러납니다.

참고로 정부는 2007년 7월부터 '평'을 상거래 단위로 쓰지 못하게 하고 ㎡ 표기를 의무화했습니다. 광고와 공식 서류에 ㎡만 나오고 '3.3㎡당 가격'이라는 표현이 생긴 것도 이 때문입니다. 하지만 생활에서는 여전히 평이 익숙하다 보니 매물을 볼 때마다 환산하게 됩니다.

## 전용·공용·공급·계약면적, 무엇이 다른가 🧱

분양 공고나 매물 정보에 나오는 면적에는 여러 개념이 섞여 있습니다.

| 구분 | 포함 공간 | 계산 관계 |
|---|---|---|
| 전용면적 | 현관문 안쪽의 방·거실·주방·욕실 (발코니 제외) | 기준 면적 |
| 주거공용면적 | 현관 출입구, 계단, 복도, 엘리베이터 | 같은 동 세대가 함께 쓰는 공간 |
| 공급면적(분양면적) | 전용면적 + 주거공용면적 | 아파트 '○○평형'의 기준 |
| 기타공용면적 | 관리사무소, 노인정, 커뮤니티 시설, 지하주차장 등 | 단지 전체가 함께 쓰는 공간 |
| 계약면적 | 공급면적 + 기타공용면적 | 오피스텔 분양 면적의 기준 |
| 서비스면적 | 발코니 | 위 면적 어디에도 들어가지 않음 |

전용면적은 등기부에 적히는 면적입니다. 청약 주택형을 나누는 기준이자 재산세 등 세금을 매기는 기준이기도 합니다. 주택법 제2조 제6호는 주거전용면적 85㎡ 이하 주택을 '국민주택규모'로 정하고 있습니다(수도권을 제외한 도시지역이 아닌 읍·면은 100㎡ 이하). 84㎡ 아파트가 많은 것도 이 85㎡ 기준 바로 아래에 맞춰 설계해 왔기 때문입니다.

발코니는 서비스면적이라 전용면적에도 공급면적에도 들어가지 않습니다. 같은 전용 84㎡라도 발코니를 확장한 집이 실제로 훨씬 넓게 느껴지는 이유입니다.

## 전용률 계산, 아파트와 오피스텔은 분모가 다르다 🔍

전용률은 분양받은 면적 가운데 실제로 혼자 쓰는 공간이 얼마인지 보여 주는 비율인데, 분모가 주택 유형마다 다릅니다.

- 아파트 전용률 = 전용면적 ÷ 공급면적 × 100
- 오피스텔 전용률 = 전용면적 ÷ 계약면적 × 100

아파트는 주택법, 오피스텔은 건축법을 적용받기 때문에 아파트는 공급면적으로, 오피스텔은 기타공용면적과 주차장까지 넣은 계약면적으로 분양 면적을 표시합니다. 오피스텔 전용률이 낮게 나오는 데는 이 분모 차이도 한몫합니다.

| 사례 | 분양 표기 면적 | 전용면적 | 평 환산(표기/전용) | 전용률 |
|---|---|---|---|---|
| 아파트(공급면적 기준) | 112.27㎡ | 84.99㎡ | 33.96평 / 25.71평 | 75.70% |
| 오피스텔(계약면적 기준) | 122.61㎡ | 71.47㎡ | 37.09평 / 21.62평 | 58.29% |

여러 자료를 종합하면 아파트 전용률은 대략 70~80%, 오피스텔은 50~60% 안팎입니다. 위 오피스텔은 표기 면적이 37평으로 아파트보다 넓어 보이지만, 실제 전용면적은 아파트보다 약 4평 좁습니다. 오피스텔 광고의 '○○평형'을 아파트 평형과 같은 감각으로 비교하면 안 되는 이유입니다.

분양 광고에서 오피스텔 전용률을 계약면적 대신 분양면적(주차장 제외)으로 계산해 높게 보이게 한 사례도 있었습니다. 전용률 숫자를 볼 때는 분모가 무엇인지도 함께 확인하는 편이 안전합니다.

## 3.3㎡당 가격, 어느 면적으로 나눴는지가 관건 💰

아파트 분양가와 시세를 말하는 '3.3㎡당 가격'은 보통 공급면적을 기준으로 합니다. 계산식은 다음과 같습니다.

- 3.3㎡당 가격 = 매매가(또는 분양가) ÷ (면적㎡ × 0.3025)
- ㎡당 가격 = 매매가 ÷ 면적㎡

위 아파트(공급 112.27㎡, 전용 84.99㎡)를 10억 원이라고 가정하면 결과는 이렇습니다.

| 기준 | 나누는 면적 | 결과 |
|---|---|---|
| ㎡당 가격(공급면적) | 112.27㎡ | 약 891만 원 |
| 3.3㎡당 가격(공급면적) | 33.96평 | 약 2,944만 원 |
| 3.3㎡당 가격(전용면적) | 25.71평 | 약 3,890만 원 |

같은 집인데 기준만 바꿔도 평당가가 약 945만 원(약 32%) 차이 납니다. 단지끼리 평당가를 비교하거나 기사 속 '3.3㎡당 ○○만 원'을 내 매물에 적용할 때는 반드시 같은 기준 면적으로 맞춰야 합니다. ㎡당 가격은 3.3㎡당 가격보다 숫자가 작아 같은 가격인데도 싸 보이는 착시를 주기도 합니다.

오피스텔은 계약면적이 분모라서 평당가가 아파트보다 낮게 계산되는 경향이 있습니다. 위 오피스텔을 6억 원으로 가정하면 계약면적 기준 3.3㎡당 약 1,618만 원이지만, 전용면적 기준으로는 약 2,775만 원입니다. 아파트와 오피스텔 가격을 비교하려면 둘 다 전용면적 기준으로 다시 계산해야 공정합니다.

## 실전 적용, 매물 볼 때 체크 순서 ✅

1단계: 매물 정보에서 전용면적과 공급(계약)면적을 각각 확인합니다. 보통 '공급/전용' 순서로 두 숫자가 나란히 적혀 있습니다.

2단계: 두 면적에 0.3025를 곱해 평으로 환산합니다. 전용 84.99㎡는 25.71평, 공급 112.27㎡는 33.96평입니다.

3단계: 전용률을 계산합니다. 아파트는 공급면적, 오피스텔은 계약면적으로 나눕니다. 아파트인데 전용률이 70%를 크게 밑돈다면 공용 공간이 넓은 구조인지 확인해 볼 만합니다.

4단계: 가격을 전용 평수로 나눠 '실사용 평당가'를 구합니다. 서로 다른 단지나 아파트와 오피스텔을 비교할 때는 이 값이 가장 공정한 잣대가 됩니다.

5단계: 발코니 확장 여부를 확인합니다. 서비스면적은 숫자에 잡히지 않아서 같은 전용면적이라도 확장 세대가 실제로 더 넓게 쓰입니다.

## 아파트 평수·전용률 계산기 🔢

전용면적과 공급(계약)면적, 가격을 넣으면 평 환산, 전용률, 기준별 3.3㎡당 가격이 바로 계산됩니다. 맨 아래 칸에서는 ㎡와 평을 서로 바꿔 볼 수 있습니다.

{% raw %}
<div class="pyc" id="pyc">
  <style>
    .pyc { border: 1px solid #e2e2e2; border-radius: 12px; padding: 20px; margin: 8px 0 4px; background: #fafafa; }
    .pyc .pyc__grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 14px 18px; }
    .pyc .pyc__label { display: block; font-size: 13px; color: #555; margin-bottom: 4px; }
    .pyc .pyc__field { width: 100%; box-sizing: border-box; height: 38px; padding: 0 10px; border: 1px solid #ccc; border-radius: 8px; font-size: 15px; background: #fff; color: #222; }
    .pyc .pyc__table { width: 100%; border-collapse: collapse; margin-top: 18px; background: #fff; font-size: 14px; color: #222; }
    .pyc .pyc__th, .pyc .pyc__td { border-bottom: 1px solid #ececec; padding: 9px 10px; text-align: left; }
    .pyc .pyc__td--num { text-align: right; font-variant-numeric: tabular-nums; }
    .pyc .pyc__final { background: #eef4ff; border: 1px solid #cdddff; border-radius: 12px; padding: 16px 18px; margin-top: 14px; }
    .pyc .pyc__final-label { font-size: 13px; color: #1b4fa0; }
    .pyc .pyc__final-value { font-size: 24px; font-weight: 700; color: #1b4fa0; margin-top: 2px; }
    .pyc .pyc__note { font-size: 12px; color: #777; margin-top: 12px; line-height: 1.5; }
    .pyc .pyc__sub { margin-top: 20px; padding-top: 16px; border-top: 1px dashed #ddd; }
  </style>
  <form class="pyc__form" id="pyc-form" onsubmit="return false;">
    <div class="pyc__grid">
      <div class="pyc__item"><label class="pyc__label" for="pyc-type">주택 유형</label><select class="pyc__field" id="pyc-type"><option value="apt" selected>아파트(공급면적 기준)</option><option value="op">오피스텔(계약면적 기준)</option></select></div>
      <div class="pyc__item"><label class="pyc__label" for="pyc-excl">전용면적(㎡)</label><input class="pyc__field" id="pyc-excl" type="number" min="0" step="0.01" value="84.99" inputmode="decimal"></div>
      <div class="pyc__item"><label class="pyc__label" for="pyc-supply" id="pyc-supply-label">공급면적(㎡)</label><input class="pyc__field" id="pyc-supply" type="number" min="0" step="0.01" value="112.27" inputmode="decimal"></div>
      <div class="pyc__item"><label class="pyc__label" for="pyc-price">가격(만 원)</label><input class="pyc__field" id="pyc-price" type="number" min="0" step="100" value="100000" inputmode="numeric"></div>
    </div>
  </form>
  <table class="pyc__table">
    <caption class="pyc__note">계산 결과</caption>
    <tbody>
      <tr><th class="pyc__th" scope="row">전용면적 평 환산</th><td class="pyc__td pyc__td--num" id="pyc-excl-py">-</td></tr>
      <tr><th class="pyc__th" scope="row" id="pyc-supply-py-label">공급면적 평 환산</th><td class="pyc__td pyc__td--num" id="pyc-supply-py">-</td></tr>
      <tr><th class="pyc__th" scope="row">㎡당 가격(표기 면적 기준)</th><td class="pyc__td pyc__td--num" id="pyc-sqm">-</td></tr>
      <tr><th class="pyc__th" scope="row">3.3㎡당 가격(표기 면적 기준)</th><td class="pyc__td pyc__td--num" id="pyc-py-supply">-</td></tr>
      <tr><th class="pyc__th" scope="row">3.3㎡당 가격(전용면적 기준)</th><td class="pyc__td pyc__td--num" id="pyc-py-excl">-</td></tr>
    </tbody>
  </table>
  <div class="pyc__final">
    <div class="pyc__final-label">전용률</div>
    <div class="pyc__final-value" id="pyc-ratio" aria-live="polite">-</div>
  </div>
  <p class="pyc__note" id="pyc-msg" aria-live="polite"></p>
  <div class="pyc__sub">
    <div class="pyc__grid">
      <div class="pyc__item"><label class="pyc__label" for="pyc-conv">면적 단순 환산</label><input class="pyc__field" id="pyc-conv" type="number" min="0" step="0.01" value="59" inputmode="decimal"></div>
      <div class="pyc__item"><label class="pyc__label" for="pyc-unit">입력 단위</label><select class="pyc__field" id="pyc-unit"><option value="sqm" selected>㎡ → 평</option><option value="py">평 → ㎡</option></select></div>
    </div>
    <p class="pyc__final-value" id="pyc-conv-out" aria-live="polite">-</p>
  </div>
  <p class="pyc__note">1평 = 400/121㎡(약 3.3058㎡), 1㎡ = 0.3025평으로 계산합니다. 발코니 등 서비스면적은 반영하지 않습니다.</p>
</div>
<script>
  (function () {
    var PY = 0.3025;
    var ids = ['pyc-type', 'pyc-excl', 'pyc-supply', 'pyc-price', 'pyc-conv', 'pyc-unit'];
    function num(id) { var v = parseFloat(document.getElementById(id).value); return isFinite(v) && v > 0 ? v : 0; }
    function fix(v, d) { var m = Math.pow(10, d); return (Math.round(v * m) / m).toFixed(d); }
    function won(v) { return Math.round(v).toLocaleString('ko-KR') + '만 원'; }
    function set(id, t) { document.getElementById(id).textContent = t; }
    function calc() {
      var isOp = document.getElementById('pyc-type').value === 'op';
      var areaName = isOp ? '계약면적' : '공급면적';
      set('pyc-supply-label', areaName + '(㎡)');
      set('pyc-supply-py-label', areaName + ' 평 환산');
      var excl = num('pyc-excl'), supply = num('pyc-supply'), price = num('pyc-price');
      var msg = '';
      set('pyc-excl-py', excl > 0 ? fix(excl * PY, 2) + '평' : '-');
      set('pyc-supply-py', supply > 0 ? fix(supply * PY, 2) + '평' : '-');
      set('pyc-sqm', supply > 0 && price > 0 ? won(price / supply) : '-');
      set('pyc-py-supply', supply > 0 && price > 0 ? won(price / (supply * PY)) : '-');
      set('pyc-py-excl', excl > 0 && price > 0 ? won(price / (excl * PY)) : '-');
      if (excl > 0 && supply > 0 && excl <= supply) {
        var r = excl / supply * 100;
        set('pyc-ratio', fix(r, 2) + '%');
        if (!isOp && r < 70) { msg = '아파트 일반 범위(약 70~80%)보다 낮은 편입니다.'; }
        if (isOp && r < 50) { msg = '오피스텔 일반 범위(약 50~60%)보다 낮은 편입니다.'; }
      } else {
        set('pyc-ratio', '-');
        if (excl > supply && supply > 0) { msg = '전용면적이 ' + areaName + '보다 클 수 없습니다. 입력값을 확인해 주세요.'; }
      }
      set('pyc-msg', msg);
      var c = num('pyc-conv');
      if (c > 0) {
        set('pyc-conv-out', document.getElementById('pyc-unit').value === 'sqm' ? fix(c, 2) + '㎡ = ' + fix(c * PY, 2) + '평' : fix(c, 2) + '평 = ' + fix(c / PY, 2) + '㎡');
      } else {
        set('pyc-conv-out', '-');
      }
    }
    for (var i = 0; i < ids.length; i++) {
      document.getElementById(ids[i]).addEventListener('input', calc);
      document.getElementById(ids[i]).addEventListener('change', calc);
    }
    calc();
  })();
</script>
{% endraw %}

## 총평 📊

평수 계산 자체는 0.3025를 곱하면 끝나는 단순한 일입니다. 정작 헷갈리는 부분은 '어느 면적의 평수인가'입니다. 아파트의 '34평'은 공급면적, 등기부와 세금의 84㎡는 전용면적, 오피스텔의 분양 평형은 계약면적 기준입니다. 같은 집이 기준에 따라 25평도 되고 34평도 됩니다. 평당가 차이는 30%를 넘기도 합니다.

매물이나 분양 단지를 비교할 때는 전용면적을 공통 기준으로 삼아 평수와 평당가를 다시 계산해 보시기 바랍니다. 아파트와 오피스텔처럼 면적 표기 방식이 다른 상품을 나란히 놓을 때는 특히 그렇습니다.

※ 본 글은 정보 제공 목적이며 투자 조언이 아닙니다.

## 출처 📚

- [주택법 제2조(정의) 국민주택규모 조문 - korea.legal](https://korea.legal/wiki/%ec%a3%bc%ed%83%9d%eb%b2%95-%ec%a0%9c2%ec%a1%b0/)
- [[집피지기] 전용? 공용?…헷갈리는 아파트 면적 '총정리' - 뉴시스](https://www.newsis.com/view/NISX20201218_0001275460)
- [오피스텔 계약면적엔 '주차장' 등도 포함 돼 - 뉴시스](https://mobile.newsis.com/view/NISX20200131_0000904510)
- [분양면적·계약면적 "뭐가 다르지?" - 경남신문](https://knnews.co.kr/news/articleView.php?idxno=513775)
- [집·방 평수, 전용률 계산 방법 - 집품](https://zippoom.com/블로그/집-방-평수-전용률-계산방법/70)
- [7월부터 '평·돈·근' 못쓴다 - 머니투데이](https://www.mt.co.kr/index.php/article/2007062206164702138)
- ['3.3㎡(1평)당' 단위 못쓴다 - 이투데이](https://www.etoday.co.kr/news/view/138709)
