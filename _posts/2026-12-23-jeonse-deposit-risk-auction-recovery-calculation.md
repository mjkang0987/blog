---
layout: post
title: "깡통전세 계산법, 전세가율·부채비율과 경매 시 보증금 회수액 계산기 🧮"
date: 2026-12-23 07:00:00 +0900
lang: ko
permalink: /2026/12/23/jeonse-deposit-risk-auction-recovery-calculation/
page_id: 2026-12-23-jeonse-deposit-risk-auction-recovery-calculation
image: /assets/og/2026-12-23-jeonse-deposit-risk-auction-recovery-calculation-ko.png
summary: "전세 계약 전에 깡통전세 위험을 숫자로 따지는 방법을 정리했습니다. 전세가율과 부채비율 공식, 근저당 채권최고액 읽는 법, 경매 배당 순서와 소액임차인 최우선변제를 반영해 낙찰가율별 보증금 회수액을 계산하는 계산기를 담았습니다."
description: "깡통전세 위험을 전세가율·부채비율로 계산하고, 낙찰가율·채권최고액·최우선변제를 넣어 경매 시 보증금 회수액을 계산기로 확인하는 방법입니다."
categories: [부동산]
tags: [깡통전세, 깡통전세 계산, 전세가율, 부채비율, 채권최고액, 근저당, 경매 배당 순서, 낙찰가율, 보증금 회수, 소액임차인, 최우선변제, 전세 계약 전 확인, 전세사기 예방, 보증금 계산기]
---

깡통전세인지는 **(선순위 채권최고액 + 내 보증금) ÷ 집 시세**로 먼저 가늠합니다. 이 비율이 높을수록 집이 경매로 넘어갔을 때 보증금을 다 돌려받지 못할 가능성이 커집니다. 다만 비율만으로는 부족합니다. 실제로 얼마를 돌려받을지는 낙찰가가 시세의 몇 %에서 정해지느냐와 배당 순서에 달려 있으니 두 가지를 함께 넣어 계산해 봐야 합니다. 🧮

**TL;DR**
- 전세가율은 보증금 ÷ 시세, 부채비율은 (선순위 채권최고액 + 보증금) ÷ 시세입니다. 위험선은 자료마다 70~80%로 다르고 법으로 정한 기준은 없습니다.
- 경매에서는 집행비용과 소액임차인 최우선변제 등을 먼저 확인합니다. 근저당과 임차보증금은 권리의 선후를 따지며, 당해세와 임차보증금의 배당 순서는 대항요건·확정일자와 세금의 법정기일에 따라 달라질 수 있습니다.
- 낙찰가율 80%를 가정하면 시세 3억 원 집에 채권최고액 1억 2,000만 원, 보증금 2억 원인 세입자는 8,300만 원을 못 돌려받는다는 계산이 나옵니다.

## 📐 전세가율과 부채비율, 두 가지 공식

깡통전세를 따질 때 쓰는 비율은 두 가지입니다.

| 지표 | 공식 | 보는 것 |
|---|---|---|
| 전세가율 | 보증금 ÷ 매매 시세 × 100 | 집값 대비 보증금 크기 |
| 부채비율 | (선순위 채권최고액 + 보증금) ÷ 매매 시세 × 100 | 집에 걸린 빚 전체 |

전세가율만 보면 놓치는 게 있습니다. 보증금이 시세의 60%라도 집주인이 같은 집을 담보로 대출을 받아 두었다면, 경매에서 그 대출이 내 보증금보다 먼저 배당될 수 있습니다. 그래서 등기부등본 을구의 근저당 채권최고액까지 보증금에 더한 **부채비율**이 더 정확한 신호입니다.

위험선을 몇 %로 볼지는 자료마다 다릅니다. 2014년 경향신문 기사는 대출금과 전세금의 합이 집값의 70%를 넘으면 깡통전세로 봤습니다. 당근부동산의 근저당 해설은 80%를 넘으면 주의 구간이라고 하면서도 지역과 집 유형에 따라 낙찰가율이 달라 절대 기준은 아니라고 덧붙입니다. 70%든 80%든 법정 기준은 아닙니다. 아래 경매 계산까지 해 보는 편이 안전합니다.

## 🏦 채권최고액은 대출 원금이 아니다

등기부등본에 적힌 근저당 금액은 실제로 빌린 돈이 아니라 **채권최고액**입니다. 은행은 이자와 연체이자까지 감안해 우선 돌려받을 수 있는 한도를 넉넉히 잡아 둡니다. 당근부동산과 로톡 해설은 모두 보통 대출액의 110~130% 수준으로 설정한다고 설명합니다.

| 채권최고액 | 설정 비율 가정 | 추정 대출 원금 |
|---|---|---|
| 1억 2,000만 원 | 120% | 약 1억 원 |
| 1억 3,000만 원 | 130% | 약 1억 원 |
| 1억 1,000만 원 | 110% | 약 1억 원 |

채권최고액은 근저당권자가 경매에서 우선 받을 수 있는 **한도**입니다. 실제 대출 잔액이 이보다 적으면 그만큼만 배당받습니다. 집주인이 대출을 일부 갚았다면 실제 위험은 등기부 숫자보다 작을 수 있습니다. 하지만 잔액은 등기부만으로는 알 수 없습니다. 계약 전에 집주인에게 대출잔액확인서를 요청하지 못한다면 채권최고액 전체를 빚으로 보고 계산하는 것이 보수적입니다. 아래 계산기도 이 방식을 씁니다.

## ⚖️ 경매 배당 순서, 누가 먼저 받나

집이 경매로 팔리면 낙찰대금을 정해진 순서대로 나눕니다. 로톡의 배당순위 해설과 세이프홈즈 정리를 맞춰 보면 큰 틀은 아래와 같습니다.

| 순위 | 받는 사람 |
|---|---|
| 0 | 경매 집행비용 |
| 1 | 필요비·유익비 |
| 2 | 소액임차인 최우선변제금, 최종 3개월분 임금 등 |
| 3 | 당해세(그 집에 매겨진 국세·지방세, 주택 임차보증금과의 관계는 법정기일에 따른 예외 있음) |
| 4 | 확정일자 임차인, 근저당 등(날짜가 빠른 순) |
| 5 이하 | 일반 임금·조세채권, 공과금, 일반채권 |

세입자에게 중요한 건 4순위입니다. 확정일자를 받은 임차인과 근저당권자는 **누가 먼저 권리를 갖췄느냐**로 순서를 가립니다. 근저당이 계약 전부터 있었다면 은행이 먼저, 내 보증금은 그 뒤입니다. 낙찰대금이 근저당까지만 겨우 채우면 후순위 보증금은 거의 못 받습니다. 2023년 법 개정으로 대항요건과 확정일자를 갖춘 주택 임차인의 보증금은 확정일자보다 법정기일이 늦은 일부 당해세가 우선 배당될 순서에서, 그 세금의 배당 가능 금액을 한도로 대신 배당받을 수 있습니다. 이 예외로 임차보증금보다 선순위인 근저당권의 배당액이 줄어들지는 않습니다. 이 글의 계산에서는 당해세가 없다고 가정합니다.

## 🛟 소액임차인 최우선변제, 근저당보다 먼저

보증금이 일정 금액 이하인 소액임차인은 보증금 중 일부를 근저당보다도 먼저 받습니다. 찾기쉬운 생활법령정보와 로톡이 정리한 현행 기준(2023년 2월 21일 시행령 개정)은 다음과 같습니다.

| 지역 | 소액임차인 보증금 기준 | 최우선변제 금액 |
|---|---|---|
| 서울특별시 | 1억 6,500만 원 이하 | 5,500만 원 |
| 과밀억제권역(서울 제외)·세종·용인·화성·김포 | 1억 4,500만 원 이하 | 4,800만 원 |
| 광역시 등·안산·광주·파주·이천·평택 | 8,500만 원 이하 | 2,800만 원 |
| 그 밖의 지역 | 7,500만 원 이하 | 2,500만 원 |

조건이 세 가지 붙습니다. 첫 번째는 한도입니다. 최우선변제액이 주택가액의 2분의 1을 넘으면 절반까지만 인정됩니다(주택임대차보호법 시행령 제10조). 두 번째는 시점입니다. 경매신청 등기 전에 집을 넘겨받고 전입신고를 마쳐 대항요건을 갖춰야 합니다. 세 번째로 어느 해 기준을 쓸지는 계약일이 아니라 **그 집에 처음 설정된 담보물권의 설정일**로 정해집니다. 2023년 2월 21일 전에 근저당이 잡힌 집이라면 위 표보다 낮은 옛 기준이 적용될 수 있습니다.

## 🧮 보증금 회수액 계산기

매매 시세, 선순위 채권최고액, 내 보증금을 넣으면 전세가율과 부채비율, 그리고 낙찰가율에 따라 경매 시 돌려받을 예상 금액이 나옵니다. 금액은 만 원 단위로 넣습니다(3억 원이면 30000).

{% raw %}
<div class="kkt" id="kkt">
  <style>
    .kkt { border: 1px solid #e2e2e2; border-radius: 12px; padding: 20px; margin: 8px 0 4px; background: #fafafa; }
    .kkt .kkt__legend { font-size: 14px; font-weight: 700; color: #333; margin: 0 0 10px; padding: 0; }
    .kkt .kkt__set { border: 0; margin: 0 0 16px; padding: 0; min-width: 0; }
    .kkt .kkt__grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 14px 18px; }
    .kkt .kkt__label { display: block; font-size: 13px; color: #555; margin-bottom: 4px; }
    .kkt .kkt__field { width: 100%; box-sizing: border-box; height: 38px; padding: 0 10px; border: 1px solid #ccc; border-radius: 8px; font-size: 15px; background: #fff; color: #222; }
    .kkt .kkt__table { width: 100%; border-collapse: collapse; margin-top: 6px; background: #fff; font-size: 14px; color: #222; }
    .kkt .kkt__th, .kkt .kkt__td { border-bottom: 1px solid #ececec; padding: 9px 10px; text-align: left; }
    .kkt .kkt__td--num { text-align: right; font-variant-numeric: tabular-nums; }
    .kkt .kkt__final { background: #eef4ff; border: 1px solid #cdddff; border-radius: 12px; padding: 16px 18px; margin-top: 14px; }
    .kkt .kkt__final-label { font-size: 13px; color: #1b4fa0; }
    .kkt .kkt__final-value { font-size: 20px; font-weight: 700; color: #1b4fa0; margin-top: 2px; }
    .kkt .kkt__note { font-size: 12px; color: #777; margin-top: 12px; line-height: 1.5; }
  </style>
  <form class="kkt__form" id="kkt-form" onsubmit="return false;">
    <fieldset class="kkt__set">
      <legend class="kkt__legend">집과 빚</legend>
      <div class="kkt__grid">
        <div class="kkt__item"><label class="kkt__label" for="kkt-price">매매 시세(만 원)</label><input class="kkt__field" id="kkt-price" type="number" min="0" step="100" value="30000" inputmode="numeric"></div>
        <div class="kkt__item"><label class="kkt__label" for="kkt-debt">선순위 채권최고액 합계(만 원)</label><input class="kkt__field" id="kkt-debt" type="number" min="0" step="100" value="12000" inputmode="numeric"></div>
        <div class="kkt__item"><label class="kkt__label" for="kkt-dep">내 전세보증금(만 원)</label><input class="kkt__field" id="kkt-dep" type="number" min="0" step="100" value="20000" inputmode="numeric"></div>
      </div>
    </fieldset>
    <fieldset class="kkt__set">
      <legend class="kkt__legend">경매 가정</legend>
      <div class="kkt__grid">
        <div class="kkt__item"><label class="kkt__label" for="kkt-rate">예상 낙찰가율(시세 대비 %)</label><input class="kkt__field" id="kkt-rate" type="number" min="0" max="150" step="1" value="80" inputmode="numeric"></div>
        <div class="kkt__item"><label class="kkt__label" for="kkt-cost">경매 집행비용(만 원)</label><input class="kkt__field" id="kkt-cost" type="number" min="0" step="10" value="300" inputmode="numeric"></div>
        <div class="kkt__item"><label class="kkt__label" for="kkt-region">소액임차인 지역 기준</label><select class="kkt__field" id="kkt-region"><option value="16500|5500" selected>서울특별시</option><option value="14500|4800">과밀억제권역·세종·용인·화성·김포</option><option value="8500|2800">광역시 등·안산·광주·파주·이천·평택</option><option value="7500|2500">그 밖의 지역</option><option value="0|0">적용 안 함</option></select></div>
      </div>
    </fieldset>
  </form>
  <table class="kkt__table">
    <caption class="kkt__note">계산 결과</caption>
    <tbody>
      <tr><th class="kkt__th" scope="row">전세가율</th><td class="kkt__td kkt__td--num" id="kkt-o-jr">-</td></tr>
      <tr><th class="kkt__th" scope="row">부채비율(채권최고액 + 보증금)</th><td class="kkt__td kkt__td--num" id="kkt-o-dr">-</td></tr>
      <tr><th class="kkt__th" scope="row">예상 낙찰가</th><td class="kkt__td kkt__td--num" id="kkt-o-bid">-</td></tr>
      <tr><th class="kkt__th" scope="row">배당할 돈(낙찰가 - 집행비용)</th><td class="kkt__td kkt__td--num" id="kkt-o-pool">-</td></tr>
      <tr><th class="kkt__th" scope="row">① 최우선변제로 먼저 받는 돈</th><td class="kkt__td kkt__td--num" id="kkt-o-prio">-</td></tr>
      <tr><th class="kkt__th" scope="row">② 선순위 근저당 배당</th><td class="kkt__td kkt__td--num" id="kkt-o-bank">-</td></tr>
      <tr><th class="kkt__th" scope="row">③ 남은 보증금 배당</th><td class="kkt__td kkt__td--num" id="kkt-o-rest">-</td></tr>
      <tr><th class="kkt__th" scope="row">회수 예상액(① + ③)</th><td class="kkt__td kkt__td--num" id="kkt-o-get">-</td></tr>
    </tbody>
  </table>
  <div class="kkt__final">
    <div class="kkt__final-label">못 돌려받는 보증금</div>
    <div class="kkt__final-value" id="kkt-result" aria-live="polite">-</div>
  </div>
  <p class="kkt__note" id="kkt-msg" aria-live="polite"></p>
  <p class="kkt__note">감정가를 매매 시세와 같다고 보고, 낙찰가를 주택가액으로 봅니다. 근저당은 계약 전에 설정돼 내 확정일자보다 앞서고, 채권최고액 전액을 배당받는다고 보수적으로 가정합니다. 다른 임차인, 당해세, 체납 세금은 없다고 봅니다. 최우선변제는 2023년 2월 21일 시행령 기준이며, 보증금이 지역 기준 이하일 때만 적용하고 낙찰가의 절반을 넘지 않게 계산합니다. 근저당 설정일이 그보다 이르면 옛 기준이 적용될 수 있습니다. 실제 배당은 법원 배당표에 따라 달라집니다.</p>
</div>
<script>
  (function () {
    var ids = ['kkt-price', 'kkt-debt', 'kkt-dep', 'kkt-rate', 'kkt-cost', 'kkt-region'];
    function num(id) {
      var raw = document.getElementById(id).value.trim();
      if (raw === '') { return NaN; }
      var v = Number(raw);
      return isFinite(v) && v >= 0 ? v : NaN;
    }
    function r1(v) { return Math.round(v * 10) / 10; }
    function man(v) { var n = Math.round(v); return n === 0 ? '0원' : n.toLocaleString('ko-KR') + '만 원'; }
    function pct(v) { return r1(v).toLocaleString('ko-KR') + '%'; }
    function set(id, t) { document.getElementById(id).textContent = t; }
    function calc() {
      var price = num('kkt-price'), debt = num('kkt-debt'), dep = num('kkt-dep');
      var rate = num('kkt-rate'), cost = num('kkt-cost');
      var reg = document.getElementById('kkt-region').value.split('|');
      var cap = parseFloat(reg[0]) || 0, prioMax = parseFloat(reg[1]) || 0;
      var msg = '';
      if (!isFinite(price) || price <= 0) { msg = '매매 시세를 입력해 주세요.'; }
      else if (!isFinite(debt)) { msg = '선순위 채권최고액을 입력해 주세요. 없는 경우 0을 입력하세요.'; }
      else if (!isFinite(dep) || dep <= 0) { msg = '전세보증금을 입력해 주세요.'; }
      else if (!isFinite(rate)) { msg = '예상 낙찰가율을 입력해 주세요.'; }
      else if (!isFinite(cost)) { msg = '경매 집행비용을 입력해 주세요. 없는 경우 0을 입력하세요.'; }
      if (msg) {
        var outs = ['kkt-o-jr', 'kkt-o-dr', 'kkt-o-bid', 'kkt-o-pool', 'kkt-o-prio', 'kkt-o-bank', 'kkt-o-rest', 'kkt-o-get'];
        for (var k = 0; k < outs.length; k++) { set(outs[k], '-'); }
        set('kkt-result', '-');
        set('kkt-msg', msg);
        return;
      }
      var bid = price * rate / 100;
      var pool = Math.max(bid - cost, 0);
      var prio = 0;
      if (cap > 0 && dep > 0 && dep <= cap) { prio = Math.min(prioMax, dep, bid / 2, pool); }
      var left = pool - prio;
      var bank = Math.min(debt, left);
      left = left - bank;
      var rest = Math.min(dep - prio, left);
      var get = prio + rest;
      var loss = dep - get;
      set('kkt-o-jr', pct(dep / price * 100));
      set('kkt-o-dr', pct((debt + dep) / price * 100));
      set('kkt-o-bid', man(bid));
      set('kkt-o-pool', man(pool));
      set('kkt-o-prio', man(prio));
      set('kkt-o-bank', man(bank));
      set('kkt-o-rest', man(rest));
      set('kkt-o-get', man(get));
      set('kkt-result', loss > 0 ? man(loss) : '0원(전액 회수 예상)');
      var safe = (pool - debt) > 0 ? (pool - debt) : 0;
      set('kkt-msg', '최우선변제 없이 보증금 전액을 돌려받으려면 보증금이 ' + man(safe) + ' 이하여야 합니다(같은 낙찰가율 기준).');
    }
    for (var i = 0; i < ids.length; i++) {
      document.getElementById(ids[i]).addEventListener('input', calc);
      document.getElementById(ids[i]).addEventListener('change', calc);
    }
    calc();
  })();
</script>
{% endraw %}

## 🔍 사례로 계산해 보기

시세 3억 원인 서울 집에 채권최고액 1억 2,000만 원짜리 근저당이 먼저 잡혀 있고, 낙찰가율 80%, 집행비용 300만 원을 가정합니다(집행비용은 계산용 가정값입니다). 보증금이 1억 6,000만 원인 경우와 2억 원인 경우를 비교하면 결과가 크게 갈립니다.

| 항목 | 보증금 1억 6,000만 원 | 보증금 2억 원 |
|---|---|---|
| 전세가율 / 부채비율 | 53.3% / 93.3% | 66.7% / 106.7% |
| 최우선변제 | 5,500만 원 | 없음(기준 초과) |
| 근저당 배당 뒤 남은 돈 | 6,200만 원 | 1억 1,700만 원 |
| 회수 예상액 | 1억 1,700만 원 | 1억 1,700만 원 |
| 못 돌려받는 돈 | 4,300만 원 | 8,300만 원 |

계산 순서는 이렇습니다. 낙찰가는 3억 원 × 80% = 2억 4,000만 원이고 집행비용을 빼면 배당할 돈은 2억 3,700만 원입니다.

보증금 1억 6,000만 원은 서울 기준 1억 6,500만 원 이하라 소액임차인에 해당합니다. 그래서 5,500만 원을 근저당보다 먼저 받습니다. 낙찰가 절반인 1억 2,000만 원보다 적어 전액 인정됩니다. 남은 1억 8,200만 원에서 근저당 1억 2,000만 원이 나가면 6,200만 원이 남고 이 돈이 나머지 보증금 1억 500만 원 몫으로 돌아옵니다. 모두 합쳐 1억 1,700만 원을 회수하고 4,300만 원을 잃습니다.

보증금 2억 원은 소액임차인 기준을 넘어 최우선변제가 없습니다. 2억 3,700만 원에서 근저당 1억 2,000만 원을 먼저 떼고 남은 1억 1,700만 원만 받으니 8,300만 원이 빕니다.

여기서 눈여겨볼 대목이 있습니다. **두 경우 모두 전세가율은 70% 아래**입니다. 전세가율만 봤다면 안전해 보였을 집이 부채비율로는 90%를 넘고 경매에서는 수천만 원이 비게 됩니다. 최우선변제를 따로 치지 않고 보면, 이 사례에서 보증금을 전액 돌려받으려면 보증금이 2억 3,700만 원 − 1억 2,000만 원 = 1억 1,700만 원 이하여야 합니다. 그러면 부채비율이 (1억 2,000만 + 1억 1,700만) ÷ 3억 = 79%로, 낙찰가율 80%와 거의 같습니다. 부채비율을 예상 낙찰가율보다 낮게 잡아야 하는 까닭입니다.

## ✅ 계약 전 체크리스트

- 등기부등본 을구에서 근저당 채권최고액을 모두 더해 부채비율을 계산합니다.
- 비슷한 집의 최근 매매 실거래가로 시세를 잡고, 지역 낙찰가율을 보수적으로 넣어 봅니다.
- 내 보증금이 소액임차인 기준에 드는지, 근저당 설정일이 2023년 2월 21일 이후인지 확인합니다.
- 다가구·다세대처럼 다른 임차인이 함께 사는 집은 선순위 보증금까지 빚으로 더해야 합니다.
- 잔금일에 전입신고와 확정일자를 받고, 잔금 직전에 등기부등본을 한 번 더 떼어 봅니다.
- 보증금 반환보증에 가입할 수 있는지도 미리 알아봅니다.

## 📝 총평

깡통전세 판단의 출발점은 전세가율이 아니라 부채비율입니다. 핵심은 집에 걸린 빚 전체를 시세와 비교해 그 비율이 예상 낙찰가율보다 낮은지 보는 것입니다. 70%나 80% 같은 숫자는 참고선일 뿐입니다. 실제 위험은 낙찰가율과 배당 순서가 정합니다.

계산기 결과는 여러 가정을 깔고 있어 실제 배당과 다를 수 있습니다. 그래도 계약서에 도장을 찍기 전에 "경매로 넘어가면 얼마가 비는가"를 한 번 숫자로 확인해 두면, 위험한 집을 걸러내는 데 충분히 쓸모가 있습니다.

※ 본 글은 정보 제공 목적이며 투자 조언이 아닙니다.

## 📚 출처

- [국가법령정보센터 — 국세기본법 제35조 제7항](https://www.law.go.kr/LSW/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1031183019)
- [국가법령정보센터 — 지방세기본법 제71조 제6항](https://law.go.kr/LSW/lsLawLinkInfo.do?chrClsCd=010202&lsJoLnkSeq=900679282)
- [찾기쉬운 생활법령정보 — 소액임차인의 우선변제권](https://www.easylaw.go.kr/CSA/template/hwp/csm/629/5-2-2-10/parsed/content.view.html)
- [로톡 — 소액임차인 최우선변제는 보증금 얼마까지 받나요](https://www.lawtalk.co.kr/posts/206804)
- [로톡 — 선순위 근저당 집이 경매 넘어가면 보증금 순위가 어떻게 되나요](https://www.lawtalk.co.kr/posts/179402)
- [로톡 — 강제경매 배당순위, 소액임차인·당해세 우선 기준](https://www.lawtalk.co.kr/posts/171168)
- [세이프홈즈 — 집이 경매로 넘어가면 누가 먼저 돈을 받을까, 경매 배당 순위 정리](https://safehomes.kr/insights/ap-68-%EC%A7%91%EC%9D%B4-%EA%B2%BD%EB%A7%A4%EB%A1%9C-%EB%84%98%EC%96%B4%EA%B0%80%EB%A9%B4-%EB%88%84%EA%B0%80-%EB%A8%BC%EC%A0%80-%EB%8F%88%EC%9D%84-%EB%B0%9B%EC%9D%84%EA%B9%8C-%EA%B2%BD%EB%A7%A4-%EB%B0%B0%EB%8B%B9-%EC%88%9C%EC%9C%84-%EC%99%84%EB%B2%BD-%EC%A0%95%EB%A6%AC)
- [로톡 — 근저당 채권최고액 초과, 채무자 상환범위는 어디까지](https://www.lawtalk.co.kr/posts/170725)
- [당근부동산 — 근저당권이란? 채권최고액 보는 법과 전세 위험 기준](https://realty.daangn.com/land-title/geunjeodang)
- [경향신문 — 깡통전세 위험 더 커졌다(2014)](https://www.khan.co.kr/article/201408131030551)
