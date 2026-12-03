# Writer spec (모든 작성 에이전트 공통)

## 독자와 문체
- 독자: 중학교 3학년. IT 지식 없음. 모든 전문용어는 처음 나올 때 쉬운 말로 풀어 주기.
- 문체: 해요체로 통일 ("~예요", "~해요"). 한 문장은 짧게. 한 문단 3~4문장.
- 각 장마다 최소 1개의 비유(callout.analogy)와 1개의 "쉽게 말하면"(callout.easy) 요약.
- 사실·숫자는 research/facts.md 에 있는 것만 사용하고, 문장 뒤에 `<span class="src">(출처: <a href="URL">매체명</a>)</span>` 로 표시. [미확인] 표시된 사실은 쓰지 않거나 "~라고 알려져 있어요" 대신 아예 빼기.
- 가상 사례는 반드시 `<span class="tag ex">가상 예시</span>` 를 붙여 실제가 아님을 밝히기.
- 이모지는 쓰지 않기 (아이콘은 .ico 안의 글자/숫자 사용).

## HTML 규칙 (head.html 의 CSS 클래스만 사용, 새 <style> 금지, 색상 리터럴 금지)
파트 하나의 골격:
```html
<section class="part" id="part-N" aria-labelledby="part-N-t">
<div class="wrap">
  <header class="part-head">
    <div class="part-no">PART N</div>
    <h2 id="part-N-t">제목</h2>
    <p>파트 소개 1~2문장</p>
  </header>

  <article class="chapter" id="ch-K">
    <header>
      <span class="ch-no">K장</span>
      <h3>장 제목</h3>
      <p class="summary">이 장을 한 문장으로</p>
    </header>
    ... 본문: <p>, <h4>, <ul>, <ol> ...
  </article>
</div>
</section>
```
사용 가능한 컴포넌트:
- 콜아웃: `<div class="callout analogy"><span class="label">비유로 이해하기</span><p>…</p></div>` — 종류: analogy(비유), easy(쉽게 말하면), term(용어 풀이), note(알아두면 좋아요), warn(주의)
- 카드 그리드: `<div class="cards"><div class="card"><span class="ico blue">A</span><h5>제목</h5><p>설명</p></div>…</div>` — ico 색: blue green orange purple red teal gray indigo. 카드는 3개 또는 4개 또는 6개 (한 줄에 혼자 남지 않게).
- 순서가 진짜 있는 단계만: `<ol class="steps"><li><b>단계 이름</b><span>설명</span></li>…</ol>`
- 표: `<div class="table-wrap"><table><thead><tr><th>…</th></tr></thead><tbody><tr><td>…</td></tr></tbody></table></div>` — FDE 행 강조는 `<tr class="hl">`
- 인용/핵심 문장: `<p class="pull">…</p>`
- 태그: `<span class="tag">Python</span>`
- 용어 사전: `<dl class="gloss"><dt>용어</dt><dd>설명</dd>…</dl>`
- FAQ: `<details class="faq"><summary>질문?</summary><div><p>답</p></div></details>`
- 그림(선택, 장당 최대 1개): `<figure class="fig"><svg viewBox="0 0 W H" role="img" aria-label="…">…</svg><figcaption>…</figcaption></figure>`
  - SVG 안 텍스트는 `<text>` (색은 CSS가 var(--fg)로 칠함; 보조 텍스트는 class="muted"). 도형 fill/stroke는 `var(--accent)`, `var(--surface)`, `var(--accent-soft)`, `var(--green)`, `var(--orange)`, `var(--purple)`, `var(--sep)`, `var(--fg-3)` 같은 CSS 변수만 사용 (style="fill:var(--accent)" 형태). 글자 크기 14~16. viewBox 안에 모든 글자가 들어가게 여유를 두기. 한글 글자 폭 ≈ font-size × 1.0 으로 계산해서 박스를 넘지 않게.
- id 규칙: 장은 `ch-1`…`ch-14`, 용어 사전은 `glossary`, FAQ 는 `faq` (h3 또는 article id).

## 분량
- 장당 본문 대략 700~1,200자(한글) + 컴포넌트. 너무 길게 늘이지 말고, 설명은 명확하게.
- 출력은 HTML 조각만. `<html>`, `<head>`, `<body>`, `<style>`, `<script>` 금지.
