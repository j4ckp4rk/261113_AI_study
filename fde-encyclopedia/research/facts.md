# FDE (Forward Deployed Engineer) 팩트 시트

- 작성일: 2026-12-03 / 작성: 리서치 에이전트
- 조사 방법: 웹 검색(WebSearch) 결과의 요약과 스니펫을 바탕으로 작성. 이 세션에서는 원문 페이지를 직접 열 수 없었음(WebFetch가 a16z.com, fortune.com, newsletter.pragmaticengineer.com을 열지 못함). 그래서 수치는 **검색 결과에 나온 문장 기준**이며, 원문 대조가 필요한 항목에는 표시를 붙였다.
- 표기 규칙
  - [확인]: 회사 공식 페이지나 공식 채용공고, 또는 여러 주요 매체에서 일치하는 사실
  - [2차]: 블로그·교육업체·애그리게이터 등 2차 출처 하나에만 근거한 사실(대체로 믿을 만하지만 원문 확인 권장)
  - [미확인]: 출처가 약하거나 서로 충돌해서 그대로 쓰면 안 되는 내용
- 출처 URL은 각 항목 끝에 적었다.

---

## 1. 정의와 기원 (팔란티어)

### 1-1. 정의
- FDE(Forward Deployed Engineer, 포워드 디플로이드 엔지니어, 국내 기사에서는 "현장 배치 엔지니어", "전방 배치 엔지니어"로도 씀)는 **고객사에 직접 들어가(embed) 고객의 실제 환경에서 소프트웨어를 함께 설계·구축·배포하는 엔지니어**를 말한다. 코딩이 업무의 중심이고, 보통 계약(판매) 이후에 투입된다. [2차] — https://www.designgurus.io/answers/detail/forward-deployed-engineer-vs-solutions-architect-vs-software-engineer-what-is-the-difference , https://www.fullstack.com/blog/forward-deployed-engineer-vs-solutions-architect-who-designs-who-ships
- "Forward deployed"는 군사 용어 '전진 배치'에서 온 표현이다. 회사 본사가 아니라 고객 현장(전선)에 나가 있다는 뜻이다. [미확인: 어원을 직접 다룬 출처는 찾지 못함. 일반적 해석으로만 쓸 것]
- 성과 기준은 "고객 환경에서 실제로 돌아가는 시스템"이다. FDE는 고객 개발, 솔루션 엔지니어링, 구현(implementation), 고객 성공(customer success)의 중간 지점에 있는 역할이며, 회사마다 정의가 표준화되어 있지 않다. [2차] — https://www.datacamp.com/blog/what-is-forward-deployed-engineer , https://www.techtarget.com/it-infrastructure/tip/When-should-you-adopt-the-forward-deployed-model

### 1-2. 팔란티어(Palantir)에서의 탄생
- FDE 모델은 팔란티어가 만든 것으로 널리 알려져 있다. 여러 국내외 기사가 "FDE의 원조는 미국 국방 테크 기업 팔란티어"라고 쓴다. [확인] — https://www.etnews.com/20260419000009 , https://www.interviewbit.com/varsity/blog/palantir-fde/
- **시작 배경:** 초기 고객이 정보기관이었는데, 이들은 보안 때문에 무엇이 필요한지 평범한 제품 조사 방식으로는 밝힐 수 없었다. 그래서 엔지니어를 고객 옆에 직접 붙였다. 이 모델은 2010년대 초반에 생겼다고 설명된다. [2차] — https://www.interviewbit.com/varsity/blog/palantir-fde/ , https://fde.academy/blog/how-palantir-invented-the-forward-deployed-engineer-model
- 초기 팔란티어 엔지니어 밥 맥그루(Bob McGrew, 이후 OpenAI 연구 책임자)의 인터뷰에 따르면, 정보기관 사용자의 업무 방식을 알기 어려웠기 때문에 회사는 **고도로 맞춤 가능한 플랫폼 + 현장 상주 인력** 방식을 택했다. 또 셰얌 산카르(Shyam Sankar)가 흔히 '서비스 업무'로 여겨지던 일을 **'제품 발견(product discovery)'의 한 방식**으로 다시 정의했다. [2차: 중국어 인터뷰 요약본] — https://hub.baai.ac.cn/view/54789
- 셰얌 산카르는 2006년 13번째 직원으로 입사했고, FDE 모델을 만든 인물로 꼽힌다. 이후 팔란티어 사장 겸 CTO가 되었다. [2차] — https://www.simpliaxis.com/resources/palantir-origin-of-the-fde
- a16z의 톰 홀랜즈(Tom Hollands)는 2026년 1월 글에서, 팔란티어가 **2011년**에 솔루션 엔지니어·통합 엔지니어(보통 엔지니어링 조직에서 지위가 낮은 직무)에게 'forward-deployed engineer'라는 새 직함을 붙였다고 설명했다. [2차: a16z 원문을 열지 못해 검색 요약 기준] — https://a16z.com/forward-deployed-job-titles/
- 다른 자료는 이 역할이 "약 20년 전" 팔란티어에서 고안되었다고 쓴다. → 시작 시점은 **2000년대 후반~2011년경**으로 출처마다 다르다. 백과사전에는 "2000년대 후반~2010년대 초"로 쓰는 것이 안전하다. [미확인: 정확한 연도]
- 한 블로그는 2016년경까지 팔란티어의 FDE 수가 일반 소프트웨어 엔지니어보다 많았다고 주장한다. [미확인: 1차 출처 없음] — https://www.interviewbit.com/varsity/blog/palantir-fde/

### 1-3. Dev / Delta / Echo
- 팔란티어 내부에는 세 가지 역할 구분이 있다.
  - **Dev(개발자):** 핵심 제품 플랫폼을 만든다. "하나의 기능(capability)을 많은 고객에게"
  - **Delta(델타) = FDSE(Forward Deployed Software Engineer):** 고객 현장에서 플랫폼을 실제로 배포·맞춤 구현하는 엔지니어. "한 명의 고객에게 많은 기능을". 소프트웨어 개발부터 데이터 엔지니어링, 고객 응대까지 폭넓은 기술이 필요하다.
  - **Echo(에코):** 고객의 임무(mission), 이해관계자, 도입·운영에 집중하는 역할. Delta가 기술 실행을 맡는다면 Echo는 고객 쪽 비즈니스와 사용자 쪽을 맡는다.
  - [2차: 팔란티어 블로그 "Dev versus Delta: Demystifying Engineering Roles at Palantir"(blog.palantir.com)를 인용한 2차 사이트 기준] — https://www.oxagile.com/article/forward-deployed-palantir-style/ , https://fde.academy/blog/palantir-deployment-strategist-vs-forward-deployed-engineer
- 맥그루의 설명에 따르면 Echo는 **고객 현장을 방문해 사용자와 대화하고, 어떤 데모나 활용 사례가 중요한지 알아내는 '현장 분석가(embedded analyst)'**였고, 계정 관리자(account manager) 역할도 겸했다. 이상적인 인재는 전직 육군 장교나 의료 전문가처럼 도메인을 아는 사람이면서, 기존 관행의 문제를 보는 '반항아(rebel)' 기질이 있는 사람이었다. [2차] — https://hub.baai.ac.cn/view/54789
- 현재 팔란티어 채용 사이트(Lever)는 "Delta", "Dev" 팀 필터를 따로 두고 있으며, 'Deployment Strategist(배포 전략가)' 공고에는 "Echo" 표기가 붙어 있다. 즉 오늘날 **Echo ≈ Deployment Strategist, Delta ≈ Forward Deployed Software Engineer**로 볼 수 있다. [확인: 채용 페이지] — https://jobs.lever.co/palantir?team=Delta , https://jobs.lever.co/palantir/6940fc9a-b79c-4935-a90f-1c6a02e54fb1
- Deployment Strategist 공고: 고객이 더 나은 결정을 하도록 데이터를 실제 업무에 연결, 새 사용자 그룹을 위한 맞춤 워크플로 구축, 교육 진행, 분석가~임원 대상 발표. 데이터셋 접근 권한 확보 근거를 만들고 **FDE와 함께 데이터를 안정적인 파이프라인으로 통합**한다. Python·R·SQL은 우대 사항. 미국 정부 부문은 보안 인가(security clearance) 필요, **출장 최대 75%**. 뉴욕 정부 부문 예시 연봉 11만~17만 달러. [확인: 공식 공고] — https://jobs.lever.co/palantir/30c2563d-9a16-4dd7-81e8-b6f646384199
- Blind 게시글들에 따르면 사내에서 Delta → Dev 전환은 쉽지 않고, 입사 면접 단계에서 정하는 편이 쉽다고 한다. [미확인: 개인 의견] — https://www.teamblind.com/post/palantir-forward-deployed-engineers-deltas-questions-t77jefma

### 1-4. 팔란티어의 자기 설명
- 팔란티어 FDSE 공고 문구: "We pioneered this unique position, embedding talented engineers directly with our customers to tackle their most pressing challenges head-on." (우리는 이 독특한 직무를 개척했다. 뛰어난 엔지니어를 고객 곁에 직접 배치해 가장 시급한 문제에 정면으로 맞선다.) [확인: 공식 공고] — https://jobs.lever.co/palantir/8c38feb7-7ca8-429e-9643-efffe2fe0428
- 팔란티어 공고가 설명하는 FDSE의 하루: 고객과 직접 일하며 문제를 이해하고 데이터 기반 솔루션을 만든다. 아키텍처 논의, 대규모 데이터 작업, 맞춤 웹앱 개발, 고객 임원과의 대화가 포함된다. [확인] — https://jobs.lever.co/palantir
- 나빌 쿠레시(Nabeel Qureshi)의 회고 "Reflections on Palantir"(2024년 10월): 2015년 여름 입사해 약 8년간 FDE로 일했다(런던 → 실리콘밸리 → 워싱턴 DC). 당시 엔지니어는 고객과 일하는 쪽(FDE)과 핵심 제품 팀으로 나뉘었고, **FDE는 보통 주 3~4일을 고객사 사무실에서 근무**했다. 실리콘밸리 회사로서는 매우 드문 방식이었다. [2차: 원문 및 중국어 번역본 요약] — https://nabeelqu.substack.com/p/reflections-on-palantir , https://www.secrss.com/articles/71324
- 쿠레시는 팟캐스트에서 팔란티어가 **FDE로 먼저 실력을 증명한 사람만 PM(제품 관리자)으로 승진시켰다**고 말했다. [2차] — https://www.lennysnewsletter.com/p/nabeel-qureshi
- 팔란티어 FDSE 연봉 예시: 직무 레벨별 Levels.fyi 기반 요약에서 팔란티어 소프트웨어 엔지니어(FDSE 포함) 총보상 중앙값 약 25만 7천 달러. [2차] — https://www.levels.fyi/t/software-engineer/title/forward-deployed-engineer

---

## 2. 2025~2026년 FDE 붐

### 2-1. 왜 AI가 FDE를 '핫'하게 만들었나 (라스트 마일 문제)
- **MIT NANDA 보고서 "The GenAI Divide: State of AI in Business 2025"(2025년 7월~8월 공개):** 기업 생성형 AI 시범사업(pilot)의 **약 95%가 손익(P&L)에 측정 가능한 효과를 내지 못했다**. 맞춤형 기업 AI 도구 중 **실제 운영(production)까지 간 것은 5%**뿐이라는 수치도 있다. 원인은 인프라나 규제보다 '학습 격차(learning gap)', 즉 "대부분의 생성형 AI 시스템이 피드백을 기억하지 못하고, 맥락에 적응하지 못하고, 시간이 지나도 나아지지 않는다"는 점으로 설명된다. [확인: Fortune 등 다수 매체] — https://fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo/ , https://www.theregister.com/2025/08/18/generative_ai_zero_return_95_percent
  - 주의: 이 연구는 300여 개 공개 AI 사례 검토 + 인터뷰·설문 기반의 '예비 결과(preliminary findings)'이며, 매체마다 "95%가 수익 0"과 "95%가 시범 단계에서 멈춤"으로 다르게 표현한다. 백과사전에는 "MIT 연구진의 2025년 보고서에 따르면 시범사업 대부분(약 95%)이 뚜렷한 성과를 내지 못했다"는 정도로 쓰는 것이 안전하다. — https://virtualizationreview.com/Articles/2025/08/19/MIT-Report-Finds-Most-AI-Business-Investments-Fail-Reveals-GenAI-Divide.aspx
  - 같은 보고서: 전문 업체에서 구매한 도구가 사내에서 직접 만든 것보다 성공률이 높은 경향. [확인] — https://www.theregister.com/2025/08/18/generative_ai_zero_return_95_percent
- **OpenAI 콜린 자비스(Colin Jarvis, FDE 총괄)의 '배포 격차(deployment gap)':** 모델이 할 수 있어 보이는 것과 사람들이 실제로 믿고 쓸 수 있는 것 사이의 거리를 말한다. 기업 AI가 막히는 이유의 약 80%는 모델 성능이 아니라 배포와 신뢰 문제이며, 모델 성능 탓은 "20% 이하"라고 말했다. [2차: 인터뷰 보도] — https://thenextweb.com/news/openai-colin-jarvis-enterprise-ai-deployment-fde-humanx , https://openai.com/index/forward-deployed-engineering-means/
- 코히어(Cohere) CEO 에이단 고메즈(Aidan Gomez): 고객 프로젝트 초기에 엔지니어를 투입하면 신뢰가 쌓이고, 고객이 정확히 필요한 것을 얻게 된다. [2차: FT 인용 보도] — https://www.eweek.com/news/openai-anthropic-cohere-ai-hiring/
- a16z 조 슈미트(Joe Schmidt), "Trading Margin for Moat: Why the Forward Deployed Engineer Is the Hottest Job in Startups"(2025년 6월 4일): 복잡한 AI 애플리케이션 기업은 낮은 초기 마진을 감수하는 대신 더 강한 경쟁 우위(해자, moat)를 얻는다. 이 역할은 흔히 프로페셔널 서비스 직원이 맡는데, FDE나 구현·솔루션 전문가로 이름을 바꿔 부르기도 한다. 진짜 해자는 **데이터가 시스템에 어디서 어떻게 들어오는지를 장악하는 것**에서 나온다. 이 글 이후 "FDE는 테크 업계에서 가장 핫한 직업"이라는 표현이 널리 퍼졌다. [2차: a16z 원문을 열지 못해 검색 요약 기준] — https://a16z.com/services-led-growth/
- 토마스 툰구즈(Tomasz Tunguz, VC), "The $10B FDE Boom": AI 기업들이 12개월 동안 FDE에 97억 5천만 달러를 약속했다고 집계. 고객이 쉽게 떠나지 못하는 이유(lock-in)는 기술보다 **조직적·제도적 전환 비용** 때문이라고 주장. [2차: 블로그 일부 발췌 기준] — https://tomtunguz.com/the-10b-fde-boom

### 2-2. 채용공고 증가 통계 (출처마다 다름에 주의)
| 수치 | 기간 | 데이터 출처 | 인용 URL |
|---|---|---|---|
| 월간 공고 800% 이상 증가 | 2025년 1월 → 9월 | Indeed (Financial Times 보도) | https://www.pymnts.com/artificial-intelligence-2/2026/forward-deployed-engineers-emerge-as-one-of-ais-fastest-growing-jobs/ , https://www.fastcompany.com/91435680/postings-for-this-ai-job-are-up-800 |
| 1,165% 증가 | 2024년 1~10월 vs 2025년 1~10월 (약 1,000건 표본) | Bloomberry/Revealera | https://www.scaler.com/topics/forward-deployed-engineer-jobs-grew-1165-percent/ |
| 4배 증가 | 2025년 기준 최근 12개월 | The Pragmatic Engineer | https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers |
| 10배 이상 | 2025년 vs 2024년 (Indeed) | The Pragmatic Engineer | https://newsletter.pragmaticengineer.com/p/is-the-fde-role-becoming-less-desirable |
| 643건 → 5,330건 (729%) | 2025년 4월 vs 2026년 4월 | Indeed | https://www.cpomagazine.com/?p=42726 |
| 1,000% 이상 (같은 기간 테크 전체 공고는 13% 증가) | 2026년 1~8월 vs 2025년 1~8월 | Lightcast (Fortune 보도, 2026-09-03) | https://www.fortune.com/2026/09/03/forward-deployed-engineers-fast-growing-six-figure-silicon-valley-job-integrate-ai-with-customers-tech-careers-palantir/ |
| 인도 공고 약 19배 | 1년간 | 보고서(Analytics India Mag 보도) | https://analyticsindiamag.com/ai-news/forward-deployed-engineer-job-postings-in-india-grew-nearly-19x-in-a-year-report |
| 42배 [미확인] | 2023 → 2025 | "LinkedIn 2026 Workforce Report"(KuCoin 뉴스 인용, 원문 미확인) | https://www.kucoin.com/news/flash/ai-industry-shifts-focus-to-deployment-engineers-as-model-hype-fades |

- 해석 주의: 원래 숫자가 작아서 증가율이 크게 보인다. 공고 수는 실제 채용 인원이나 "직함만 바뀐 기존 직무" 여부를 보여주지 않는다. [2차] — https://kdnuggets.com/forward-deployed-engineer-ais-hottest-new-career-or-consulting-with-a-better-title , https://www.ibtimes.co.in/ai-hiring-boom-pushes-fde-jobs-higher-questions-remain-907488
- 국내 전자신문(2026-04-19)은 한양대 김지운 연구원의 논문 「전방 배치 엔지니어링: 분류 체계와 정의」를 인용해 "2025년 9월 기준 FDE 공고가 8개월 만에 약 800% 증가"라고 보도. [확인] — https://www.etnews.com/20260419000009
- 미국 FDE 약 1만 7천 명 중 약 2천 명(12%)이 "1천만 달러 이상의 성과를 낸 엘리트"라는 아시아경제(2026년 11월) 보도가 있으나 방법론이 불분명. [미확인] — https://view.asiae.co.kr/en/article/2026110617203629818

### 2-3. FDE 팀을 만든 회사들 (회사별 검증)
- **OpenAI** [확인]
  - 콜린 자비스가 2025년 초 FDE 팀을 세웠다(목적: '배포 격차' 해소). — https://openai.com/index/forward-deployed-engineering-means/
  - 2025년 중 팀 규모: 자비스가 알티미터(Altimeter) 팟캐스트에서 "현재 39명, 연말까지 52명 계획"이라고 말함(Business Insider). 다른 2차 자료는 "2025년 초 2명 → 연말 52명"이라고 씀. 미국·유럽·일본에 24개 공고. [2차] — https://www.aol.com/openai-exec-said-company-using-081927152.html , https://www.zenml.io/llmops-database/forward-deployed-engineering-for-enterprise-llm-deployments
  - 2026년 5월 11일 **OpenAI Deployment Company(배포 회사)** 출범. OpenAI가 과반 지분을 가진 자회사로, FDE를 고객 조직에 배치한다. 동시에 영국 AI 컨설팅사 **토모로(Tomoro)** 인수 합의 → 약 **150명의 FDE·배포 전문가** 합류 예정(규제 승인 등 조건부). 투자 규모는 "40억 달러 투자, 기업가치 140억 달러" 등으로 보도됨. [확인: 공식 발표 + 다수 보도, 금액은 매체별 상이] — https://openai.com/index/openai-launches-the-deployment-company , https://www.constellationr.com/insights/news/openai-launches-openai-deployment-company-acquires-tomoro , https://analyticsindiamag.com/ai-news/openai-launches-4-billion-deployment-company-backed-by-top-investors
  - 2026년 10월 22일 자비스의 에세이 "What forward deployed engineering means" 공개. 팀 목표는 한 종류의 문제에서 자기 엔지니어가 필요 없게 만든 뒤 더 어려운 문제로 넘어가는 것이며, '서비스 매출'을 피하고 제품 플레이북을 만드는 데 집중한다고 소개됨. [2차: 보도 요약] — https://openai.com/index/forward-deployed-engineering-means/ , https://explainx.ai/blog/openai-forward-deployed-engineering-colin-jarvis-deployment-gap-codex-2026
- **Anthropic(앤트로픽)** [확인]
  - FDE는 'Applied AI' 조직 소속. Applied AI는 영업·제품·연구개발과 분리된 별도 부서로 설명됨. [2차] — https://www.educative.io/courses/anthropic-forward-deployed-engineer-interview/inside-anthropics-applied-ai-organization
  - 공식 공고 "Forward Deployed Engineer, Applied AI": 가장 전략적인 고객사에 직접 들어가 Claude 모델로 실제 운영용 애플리케이션을 만든다. 샌프란시스코·뉴욕·시애틀·보스턴·워싱턴DC·런던 등. "Head of Forward Deployed Engineering" 공고도 있음. [확인] — https://www.anthropic.com/careers/jobs/4985877008 , https://job-boards.greenhouse.io/anthropic/jobs/5012991008
  - 2025년 FT 보도: Applied AI 팀을 연말까지 약 5배로 키울 계획. [2차: FT 원문 미확인] — https://www.newsbytesapp.com/news/business/openai-anthropic-are-hiring-forward-deployed-engineers-to-bridge-tech-users/story , https://www.eweek.com/news/openai-anthropic-cohere-ai-hiring/
  - 2026년 10월 **Claude Frontier Academy**: 1억 달러를 들여 2027년 말까지 **1만 명의 'Frontier Deployed Engineer'** 양성 목표. 첫 과정은 의사 수련 방식을 본뜬 'Frontier Deployed Engineer Residency'. 추천(nomination)으로만 참여, 액센추어·베인·캡제미니·딜로이트·맥킨지 등 파트너 참여. 모두 '목표치'이지 결과가 아님에 유의. [확인] — https://www.anthropic.com/news/claude-frontier-academy , https://www.ciodive.com/news/anthropic-aws-forward-deployed-engineer-certifications/832308/
- **Cohere(코히어)** [2차: FT 인용 보도] — https://www.eweek.com/news/openai-anthropic-cohere-ai-hiring/
- **Scale AI** [확인: 공고]
  - "Forward Deployed Engineer, GenAI" 공고. 고객과 함께 데이터 솔루션 제공, 생성형 AI 프로젝트 주도. 샌프란시스코·뉴욕·시애틀 기본급 **17만 9,400~22만 4,250달러**. — https://job-boards.greenhouse.io/scaleai/jobs/4593571005
  - a16z 팟캐스트에서 조 슈미트와 Scale AI의 벤 샤프스타인(Ben Scharfstein)이 "Trading Margin for Moat"을 논의. [2차] — https://a16z.com/services-led-growth/
- **Salesforce(세일즈포스) / Agentforce** [확인: 공식 뉴스룸]
  - 영업·프로페셔널 서비스 분야에 수천 개 직무를 추가하며, 여기에 고객과 직접 일하는 FDE 포함. 지원 엔지니어 수백 명을 재배치했고 일부는 FDE로 이동. — https://www.salesforce.com/news/stories/forward-deployed-engineers-making-ai-jobs-more-human/
  - 2026년 4월 'FDE 파트너 네트워크' 출범: 액센추어·딜로이트 + PwC·슬랄롬·IBM 컨설팅 등 30여 개사. 이들이 성공한 Agentforce 구축의 3분의 1을 이끌었다고 회사가 밝힘. — https://www.salesforce.com/news/stories/salesforce-launches-forward-deployed-engineer-partner-network-announcement/
  - 영국 FDE 약 95명 → 2배로 늘릴 계획(Dreamforce 2026). — https://itpro.com/security/salesforce-doubles-down-on-forward-deployed-engineers-in-uk-agentforce-push
  - "FDE 1,000명 채용"이라는 숫자는 툰구즈 블로그 각주에만 나옴. [미확인] — https://tomtunguz.com/the-10b-fde-boom
- **Databricks(데이터브릭스)** [확인: 공식 채용 페이지]
  - "Forward Deployed Engineering 팀은 가장 전략적인 고객과 데이터·AI 솔루션을 설계·구축·운영화하는 고객 대면 소프트웨어 엔지니어링 팀". 데이터 수집 → ML/AI 모델 통합 → 사용자용 애플리케이션까지 운영 시스템을 전달. 'Deployment Strategist(FDE)'라는 별도 직무가 고객 문제의 'PM' 역할을 함. — https://www.databricks.com/company/careers/professional-services-operations/sr-forward-deployed-engineer-8657065002
- **Sierra(시에라)** [확인: 공식 블로그]
  - FDE 대신 **'에이전트 엔지니어(Agent Engineer)'**라는 직함을 의도적으로 씀. 고객 집착(customer obsession)만이 아니라 기술 업무의 성격을 담기 위해서라고 설명. 하루 수천 건의 고객 대화를 처리하는 AI 에이전트를 고객과 함께 만들어 출시. "Forward Deployed Infrastructure Engineer" 공고도 있음. — https://sierra.ai/blog/meet-the-ai-agent-engineer , https://latent.space/p/forward-deployed-engineers-aiewf
- **Harvey(하비, 법률 AI)** [확인: 공식 채용 페이지]
  - "Founding Forward Deployed Engineer"(뉴욕), "Senior Full Stack Software Engineer, Forward Deployed", "Director, Forward Deployed Engineering" 공고. 대형 로펌(Am Law), 대기업 법무팀 등에 상주. 문서 검토·계약 분석·컴플라이언스·M&A 실사 같은 법률 업무 이해 우대. 별도로 변호사 출신으로 구성된 'Legal Engineer' 팀이 있음. — https://www.harvey.ai/company/careers/e8dbf438-3086-42af-810e-4f4459cf7400 , https://builtin.com/job/forward-deployment-engineer/7406694
- **Google Cloud(구글 클라우드)** [확인: 다수 보도]
  - 토머스 쿠리안 CEO가 AI 전담 FDE 조직 인원 모집, 미국·런던·파리·홍콩 등 59개 직무. 수백 명 채용 보도(The Information 인용). — https://www.ciodive.com/news/google-cloud-forward-deployed-engineering-jobs/820233/
  - 액센추어와 'Accenture Gemini Enterprise Business Group' 설립, 약 1,000명의 FDE 인력 구성 계획. — https://www.itpro.com/business/business-strategy/google-cloud-and-accenture-launch-new-business-group-to-embed-forward-deployed-engineers-with-customers
- **AWS** — FDE를 위한 기술 자격증 2종과 무료 교육 과정 3종 발표. [확인] — https://www.ciodive.com/news/anthropic-aws-forward-deployed-engineer-certifications/832308/
- **C3.ai** — Levels.fyi에 FDE 직함 보상 데이터 존재. [확인] — https://www.levels.fyi/companies/c3ai/salaries/software-engineer/title/forward-deployed-engineer

---

## 3. 하는 일, 배포 과정, 요구 역량

### 3-1. 일상 업무
- 고객사에 들어가 문제 정의 → 데이터·시스템 연결 → 프로토타입 → 운영 배포 → 사후 개선까지 맡음. Sierra는 에이전트 엔지니어가 "파일럿에서 프로덕션까지" 에이전트를 책임진다고 설명. [2차] — https://www.datainterview.com/blog/sierra-forward-deployed-engineer-interview
- 팔란티어 FDSE: 아키텍처 논의, 대규모 데이터 처리, 맞춤 웹앱 개발, 고객 임원 미팅. [확인] — https://jobs.lever.co/palantir
- 국내 조사(요즘IT·비욘드디플로이 설문, 응답자 152명): FDE 성격의 일을 하는 사람들은 업무 시간의 **63%를 고객 업무 파악과 문제 정의**에 쓴다고 답함. [2차] — https://yozm.wishket.com/magazine/detail/4047/
- OpenAI FDE 팀 목표: 한 문제 유형을 풀고 나면 그 해법을 제품·플레이북으로 만들어 다음엔 엔지니어가 필요 없게 하는 것. [2차] — https://explainx.ai/blog/openai-forward-deployed-engineering-colin-jarvis-deployment-gap-codex-2026
- 국내 공고 117건 중 **54%**가 현장 결과물을 재사용 가능한 제품·자산으로 정리하는 일을 요구. [2차] — https://yozm.wishket.com/magazine/detail/4046/

### 3-2. 배포 생애주기 (공고 문구를 종합한 일반 모델)
1. 발견(Discovery): 고객 현장 방문, 사용자 인터뷰, 문제 정의 (Palantir Echo/Deployment Strategist, Databricks Deployment Strategist가 주로 담당)
2. 데이터 접근·통합: 데이터 접근 권한 확보 → FDE가 안정적 파이프라인으로 통합 (팔란티어 공고) — https://jobs.lever.co/palantir/30c2563d-9a16-4dd7-81e8-b6f646384199
3. 프로토타입·데모 → 평가(evals)로 품질 측정
4. 운영(production) 배포: 신뢰성·관측성(observability)·지연시간·확장성·재시도·대체 전략 (Scale AI 'Frontier Agent Engineer' 공고) — https://job-boards.greenhouse.io/scaleai/jobs/4712145005
5. 교육·도입 정착 → 학습 내용을 핵심 제품팀에 피드백
- 위 단계 구분 자체는 여러 공고를 종합한 정리이며 공식 표준은 아님. [2차 종합]

### 3-3. 실제 채용공고의 요구 사항 (5개 사례)
1. **Anthropic – Forward Deployed Engineer, Applied AI**: 고객 대면 기술직 또는 컨설팅 경험 있는 소프트웨어 엔지니어로 **4년 이상**, 학사 또는 동등 경력. 기본급 **20만~30만 달러**(다른 공고는 28만~32만 달러). — https://www.anthropic.com/careers/jobs/4985877008 , https://builtin.com/job/forward-deployed-engineer/7698230
2. **OpenAI – FDE 계열 공고**: LLM·생성형 모델 기반 시스템을 구축·배포한 경험(AI Infra FDE), Postgres/MySQL 등 관계형 DB 경험(NYC FDSE), 고객 대면 기술 전달 리더십 7년 이상(Deployment Lead). **출장: Deployment Lead 25~50%(때로 그 이상), Manager 최대 25%, Platform Engineer 보통 10% 미만**. AI Infra FDE 연봉 18만 5천~30만 달러(제3자 잡보드 기준). — https://openai.com/careers/deployment-lead-fde-sf-san-francisco/ , https://openai.com/careers/manager-forward-deployed-engineering-nyc-new-york-city/ , https://jobs.thrivecap.com/companies/openai-3-3b1ed8d5-5b3a-45b4-af49-e30a27910b3b/jobs/98188100-forward-deployed-engineer-fde-ai-infra-sf
3. **Databricks – Sr. Forward Deployed Engineer**: 데이터 엔지니어링·데이터 플랫폼·소프트웨어 엔지니어링 **6년 이상**, **Python·Scala·JavaScript/TypeScript** 능숙. 고객사 **출장 20%**. 기본급 18만 2천~25만 208달러. — https://www.databricks.com/company/careers/professional-services-operations/sr-forward-deployed-engineer-8657065002
4. **Scale AI – Senior Forward Deployed AI Engineer, Enterprise**: FDE·필드 엔지니어링·기술 계정 관리 경력, 머신러닝 배경(모델 학습·파인튜닝 실무), 보안·규제(SOC 2, GDPR, HIPAA) 이해, 컨테이너·CI/CD, **벡터 데이터베이스**. — https://builtin.com/job/forward-deployed-engineer/6934349
5. **DevRev – Forward Deployed Engineer / Applied AI**: TypeScript·JavaScript·Python, 3~5년 이상, **LLM, 프롬프트 엔지니어링, RAG(검색 증강 생성), 함수 호출(function calling), 에이전트 AI 검증용 평가(evals) 구축**. 고객 대면 약 30%, 직접 코딩·통합 70~80%. — https://job-boards.greenhouse.io/devrev/jobs/5668875004
- 기타: Raydar 공고는 "고객 워크플로에 LLM·검색 기능을 넣고 결과를 측정할 evals를 만든 경험", Relanto 공고는 프롬프트·에이전트·RAG·NL2SQL 평가 파이프라인과 "LLM-as-judge" 채점, 사람 검토 루프를 요구. — https://apply.workable.com/raydar/jobs/view/CFA10EEAE7.md , https://relanto.keka.com/careers/jobdetails/129188
- **공통 테마 요약**: ① Python(+TypeScript) 실전 코딩 ② LLM API·RAG·에이전트·함수 호출 ③ 평가(evals) 설계 ④ 데이터 엔지니어링·DB·클라우드·보안 ⑤ 고객 대면 소통·발표 ⑥ 출장(대략 10~50%, 팔란티어 정부 부문은 최대 75%)
- 팔란티어 한국 FDSE 공고(영문 미러): **한국어·영어 유창성 필수**, 컴퓨터공학·수학·데이터과학 등 배경 우대, 출장 25~50% 선호. [2차: 미러 사이트, 공식 공고와 동일 여부 미확인] — https://www.wanted.co.kr/wd/391547 , https://builtin.com/job/forward-deployed-software-engineer/9562633

---

## 4. 다른 직무와 비교

| 직무 | 핵심 차이 | 출처 |
|---|---|---|
| 소프트웨어 엔지니어(SWE, 제품팀) | 하나의 기능을 많은 고객에게(팔란티어 Dev). FDE는 한 고객에게 많은 기능을(Delta). SWE는 고객을 거의 만나지 않음 | https://www.oxagile.com/article/forward-deployed-palantir-style/ , https://nabeelqu.substack.com/p/reflections-on-palantir |
| 솔루션 엔지니어 / 세일즈 엔지니어 | 판매 전(pre-sale) 데모·기술 검증 중심, 커미션·변동 보너스가 붙는 경우가 많음. FDE는 판매 후 실제 운영 코드를 씀 | https://www.designgurus.io/answers/detail/forward-deployed-engineer-vs-solutions-architect-vs-software-engineer-what-is-the-difference |
| 솔루션 아키텍트 | 구현 계획을 설계, 코딩은 주로 프로토타입·기술 적합성 확인용. 판매 후반부~구현까지 관여. "누가 설계하고 누가 출시하는가"의 차이 | https://www.fullstack.com/blog/forward-deployed-engineer-vs-solutions-architect-who-designs-who-ships |
| 컨설턴트 | 정해진 계약 기간에 보고서·로드맵을 내고 끝남. 서비스 회사 컨설턴트는 여러 고객에게 시간 단위로 청구. FDE는 제품 회사 소속으로 시스템을 직접 만들고 남음 | https://www.designgurus.io/answers/detail/forward-deployed-engineer-vs-solutions-architect-vs-software-engineer-what-is-the-difference , https://sdtimes.com/?p=60689 |
| 고객 성공(Customer Success, CSM) | 도입·활용·관계 성과를 책임. FDE는 배포된 시스템 자체를 책임. 툰구즈는 "FDE가 새로운 CSM"이라고 주장(의견) | https://tomtunguz.com/fde-cs/ , https://www.techtarget.com/it-infrastructure/tip/When-should-you-adopt-the-forward-deployed-model |
| ML 엔지니어 | 보통 모델 개발·학습을 책임짐. FDE는 이미 있는 모델을 고객 환경에 붙여 운영. (Scale AI처럼 파인튜닝 경험을 요구하는 FDE 공고도 있음) | https://www.educative.io/courses/anthropic-forward-deployed-engineer-interview/fde-vs-solutions-ml-and-sales-engineers , https://builtin.com/job/forward-deployed-engineer/6934349 [ML 엔지니어 경계는 2차, 일부 미확인] |
| 국내 SI 파견 개발자 | SI는 "정해진 것을 정확히 만드는 일", FDE는 "무엇을 만들지 정하는 것부터가 일"이며 계약 후에도 성과가 날 때까지 책임 | https://zdnet.co.kr/view/?no=20260807111657 , https://yozm.wishket.com/magazine/detail/4047/ |

- 직함은 표준화되어 있지 않다. 구글 클라우드는 비슷한 역할을 "customer engineer", AWS는 "solutions architect"라고 부르기도 한다. [2차] — https://www.tryexponent.com/blog/forward-deployed-engineer-vs-solutions-architect
- 이름이 FDE여도 실제로는 솔루션 아키텍트·컨설턴트와 구분이 어려워지고 있다는 비판(아래 7장). — https://blog.pragmaticengineer.com/the-pulse-forward-deployed-engineering-heats-up-again/

---

## 5. 커리어 경로

### 5-1. 진입 경로
- 신입: 팔란티어는 "Forward Deployed Software Engineer, New Grad"와 인턴십 공고를 냄. [확인] — https://jobs.lever.co/palantir/2e6b0ac8-83e9-4be5-a3aa-cf319f751728/apply , https://jobs.lever.co/palantir/b3d81928-6c26-432f-8a0a-36602c2eefcb
- 경력직: 소프트웨어·데이터 엔지니어, 솔루션 엔지니어, 기술 컨설턴트 출신이 많음(공고가 이런 경력을 관련 경력으로 인정). [2차] — https://work.turing.com/r/voB8q15QDa
- 국내: FDE 공고 107건의 최소 경력 **중앙값 3년**, 약 **21%(22건)는 신입·경력 무관**. 설문 응답자의 이전 직무는 개발자 41%, PL·PM 18%, 데이터 직군 17% 등. [2차] — https://yozm.wishket.com/magazine/detail/4046/
- Anthropic Frontier Academy, AWS FDE 자격증처럼 기업이 직접 양성 경로를 만들기 시작함(2026). [확인] — https://www.anthropic.com/news/claude-frontier-academy

### 5-2. 레벨(사다리)
- FDE → Senior FDE → Principal/Staff FDE → Director → VP of Forward Deployed Engineering 사다리가 큰 회사들에서 만들어지는 중. [2차] — https://fde.academy/blog/forward-deployed-engineer-career-after-fde
- 실제 공고 예: OpenAI(Manager, Deployment Lead, Platform Engineering Manager), Anthropic(Head of FDE, FDE Manager), Harvey(Director of FDE). [확인] — https://openai.com/careers/manager-forward-deployed-engineering-nyc-new-york-city/ , https://www.anthropic.com/careers/jobs/5012991008

### 5-3. 이후 진로(exit)
- **PM(제품 관리자):** 가장 많이 언급되는 진로. 팔란티어는 FDE로 증명한 사람만 PM으로 승진시켰다(쿠레시). [2차] — https://www.lennysnewsletter.com/p/nabeel-qureshi , https://www.scaler.com/topics/is-fde-a-career-dead-end/
- **창업자:** 팔란티어 출신 창업이 많음 — "팔란티어 마피아".
  - Crustdata 집계: 전 팔란티어 직원이 세운 회사 **266개**(약 7,600명의 전직자 데이터, 2026-11-16 기준). xAI, 안두릴(Anduril), 칼시(Kalshi) 등 포함. [2차: 데이터셋] — https://crustdata.com/tools/company-mafia/palantir
  - Mint(2025년 8월): 팔란티어 출신이 창업했거나 이끄는 테크 기업 **350개 이상**, 그중 최소 12개가 기업가치 10억 달러 이상. 출처가 팔란티어 출신 투자 펀드 운영자라 홍보성일 수 있음. [2차] — https://www.magzter.com/nb/stories/newspaper/Mint-Bangalore/THE-PALANTIR-MAFIA-BEHIND-SILICON-VALLEYS-HOTTEST-STARTUPS
  - 안두릴은 2017년 트레 스티븐스(Trae Stephens) 등 팔란티어 출신 3명이 공동 창업. [2차] — https://proton.me/blog/palantir-modern-warfare
  - "FDE 출신이 세운 회사 111개 이상"이라는 수치 [미확인] — https://www.simpliaxis.com/resources/fde-exit-paths
  - 레니 팟캐스트 에피소드 제목: "How Palantir built the ultimate founder factory"(쿠레시). — https://www.lennysnewsletter.com/p/nabeel-qureshi
- **엔지니어링 매니저, 스태프·프린시펄 엔지니어, 솔루션 아키텍처 리더, 고객 엔지니어링 총괄** 등. [2차] — https://fde.academy/blog/forward-deployed-engineer-career-after-fde
- 반론: 일부 엔지니어는 순수 '소프트웨어 엔지니어' 직함이 이직에 더 유리하며, 채용 담당자에게 FDE는 "엔지니어 이름을 단 고객 서비스 직무"로 읽힐 수 있다고 봄. [2차] — https://www.scaler.com/topics/is-fde-a-career-dead-end/

---

## 6. 보상(연봉)

### 6-1. 미국 (단위: 미국 달러, 연)
- **Levels.fyi 전체 FDE 중앙값(총보상, TC): 20만 5천 달러**(25% 17.2만 / 75% 27.7만 / 90% 35만), 2026-09-08 업데이트. 'Applications' 세부 분야 필터 기준이라 전체 대표값은 아님. [2차: 검색 요약] — https://www.levels.fyi/t/software-engineer/title/forward-deployed-engineer
- 회사별 Levels.fyi 중앙값 TC: Scale AI 약 35.1만 / Google 약 29.2만(L4 28.4만) / C3.ai 약 18~20만 / 팔란티어 소프트웨어 엔지니어(FDSE 포함) 약 25.7만. [2차] — https://www.levels.fyi/da-dk/companies/scale-ai/salaries/software-engineer/title/forward-deployed-engineer , https://www.levels.fyi/companies/google/salaries/software-engineer/title/forward-deployed-engineer , https://www.levels.fyi/companies/c3ai/salaries/software-engineer/title/forward-deployed-engineer
- 공고에 적힌 **기본급(base)** (2025~2026 공고):
  - Anthropic FDE: 20만~30만(일부 공고 28만~32만, 2026년 8월 리스팅) — https://www.anthropic.com/careers/jobs/4985877008 , https://jobs.generalcatalyst.com/companies/anthropic/jobs/89778489-forward-deployed-engineer
  - OpenAI FDE(AI Infra, SF): 18.5만~30만(제3자 잡보드) — https://jobs.thrivecap.com/companies/openai-3-3b1ed8d5-5b3a-45b4-af49-e30a27910b3b/jobs/98188100-forward-deployed-engineer-fde-ai-infra-sf
  - Scale AI FDE, GenAI: 17.94만~22.425만 — https://job-boards.greenhouse.io/scaleai/jobs/4593571005
  - Databricks Sr. FDE: 18.2만~25.02만 — https://www.databricks.com/company/careers/professional-services-operations/sr-forward-deployed-engineer-8657065002
  - Palantir Deployment Strategist(뉴욕, 정부 부문): 11만~17만 — https://jobs.lever.co/palantir/30c2563d-9a16-4dd7-81e8-b6f646384199
  - Sierra: 출처마다 12.7만~39만으로 크게 엇갈림 [미확인] — https://www.tryexponent.com/jobs/fde/sierra
- 기본급에 주식(equity)·보너스가 더해지므로 총보상은 기본급보다 큼. Exponent는 Anthropic FDE 총보상을 35만~55만 달러로 추정. [2차: 추정치] — https://www.tryexponent.com/jobs/fde/anthropic
- 최상위 FDE 총보상 58.6만~145만 달러(주식·보너스 비중 52~66%)라는 Entrepreneur 보도, "Anthropic·팔란티어 스태프 FDE 60만 달러 이상"이라는 LinkedIn 주장 → **극소수 최상위 사례, [미확인]**. — https://www.entrepreneur.com/business-news/companies-are-paying-up-to-1-45-million-for-this-in-demand-job
- 국내 기사 표현: "OpenAI 미국 공고 기준 FDE 연봉 약 2억~4억 원대", "연봉 4억 일자리". [2차: FT 인용 보도] — https://v.daum.net/v/20260415040214471 , https://www.etnews.com/20260419000009

### 6-2. 한국
- **국내 FDE 평균 연봉 통계는 찾지 못했다. [미확인]** 요즘IT 공고 분석(117건)에서도 연봉 항목은 확인되지 않음. 백과사전에서는 "공개된 통계가 아직 없다"고 쓰는 것이 정확함. — https://yozm.wishket.com/magazine/detail/4046/
- 국내 FDE 공고 현황(요즘IT, 2026-11-09 기준): **89개 회사, 117건**. 주로 자체 제품이 있는 AI 회사, AX(AI 전환) 전문 회사, 그리고 CJ올리브영·크래프톤·토스처럼 FDE를 직접 두려는 사업 회사. 대형 IT 서비스사(LG CNS, KT, SK AX)는 'FDE' 직함 공개 공고는 내지 않았음. 유형은 ① 고객사 상주 풀스택형 ② 모델·인프라 운영 MLOps형 ③ 사내 업무 자동화 AX PM형. 크래프톤 공고는 사내 현업 부서에 파견되는 사례. [2차] — https://yozm.wishket.com/magazine/detail/4046/ , https://yozm.wishket.com/magazine/detail/4031/
- **삼성SDS**: 2026-09-08 '리얼 서밋 2026'에서 OpenAI·Anthropic·액센추어 등과 협력해 AX 전문 FDE를 **연내 200여 명**으로 늘리겠다고 발표. 구축부터 실제 운영까지 맡는 '엔드투엔드 FDE' 지향. 회사 블로그에 "The rise of the forward deployed engineer" 인사이트 글 게재. [확인] — https://www.dt.co.kr/article/12082650 , https://www.newsis.com/view/NISX20260908_0003780077 , https://www.samsungsds.com/kr/insights/the-rise-of-the-forward-deployed-engineer.html
- **KT**: 2026년 7월 팔란티어와 사내 AI 해커톤 등 FDE('AX 셰르파') 육성 발표 → 8월, AX 사업부문 전 직원의 FDE 전환 추진 및 **2년 내 500명 이상** 육성 계획 보도. [확인] — https://www.ddaily.co.kr/page/view/2026071616471493360 , https://biz.sbs.co.kr/amp/article/20000329042 , https://view.asiae.co.kr/en/article/2026081720095082542
- **LG CNS**: 2026년 4월 컨퍼런스콜에서 팔란티어 파트너십을 통해 FDE를 육성하겠다고 밝힘. [2차] — https://en.edaily.co.kr/news/eda202607055242
- **팔란티어 코리아**: 서울 근무 FDSE(주니어, 하이브리드) 및 "Deployment Strategist - Korea Forward Deployed" 공고. [확인: 공고] — https://jobs.lever.co/palantir/1a53939d-8ffa-4570-b31a-6d0bc53fdb59 , https://builtin.com/job/forward-deployed-software-engineer/9562633 , https://www.wanted.co.kr/wd/391547
- **기타**: 현대카드·크래프톤 FDE 채용 보도. 데이원컴퍼니 'Day1 AI Deployment Company' FDE 채용(서울대 공지 2026-08-26). [2차] — https://v.daum.net/v/5JLfHcu5jC , https://cse.snu.ac.kr/en/community/notice/25445
- 업스테이지 등 국내 AI 모델 회사의 FDE 직함 공고는 이번 조사에서 확인 못 함. [미확인]
- 국내 기사 목록(2025~2026):
  - 전자신문 「[FDE 급부상] 팔란티어 시작하고 오픈AI·구글 가세…채용공고 800% 증가」(2026-04-19) — https://www.etnews.com/20260419000009
  - 「AI 뜨자 채용률 800% 늘었다…연봉 4억 일자리 'FDE' 뭐길래」(2026-04-15) — https://v.daum.net/v/20260415040214471
  - 아시아경제 「AI 대량 배포 준비하는 빅테크들」(2026-05-14) — https://view.asiae.co.kr/article/2026051415342494983
  - 지디넷코리아 「[비욘드IT] 오픈AI·팔란티어도 쓰는 'FDE'...SI 파견직과 뭐가 다를까」(2026-08-07) — https://zdnet.co.kr/view/?no=20260807111657
  - 「"AI·현장 잇는 FDE 모셔라" 불붙은 기업들」 — https://v.daum.net/v/5JLfHcu5jC
  - 테크42 「"코딩도 하고 고객과 소통까지"...AI업계 신종 직무 '현장배치 엔지니어(FDE)' 인기」 — https://www.tech42.co.kr/?p=110357
  - ITWorld 「코드보다 결과물, 포워드 배포 엔지니어의 급부상」 — https://www.itworld.co.kr/article/4172077/
  - 요즘IT FDE 연속 기사(4031, 4046, 4047) — https://yozm.wishket.com/magazine/detail/4046/

---

## 7. 장점·단점·비판

### 7-1. 장점
- 고객의 실제 문제를 직접 풀고 결과를 눈으로 봄. 다양한 산업(에너지, 정부, 금융 등)을 경험. [2차] — https://builtin.com/articles/palantir-meet-your-coworker
- 제품 감각을 기르기 좋아 PM·창업으로 이어지는 경우가 많음(팔란티어 사례). — https://www.lennysnewsletter.com/p/nabeel-qureshi
- 고객과 소통하는 일을 좋아하는 신입에게는 좋은 진입로라는 의견. [2차: LinkedIn 의견] — https://my.linkedin.com/in/chengyangong
- 수요가 많아 보상이 높은 편(6장).

### 7-2. 단점 — 번아웃·출장
- 잦은 출장이 번아웃의 주된 원인이며, 다른 엔지니어 직무보다 빨리 지친다는 실무자 증언(LeadDev 2026 보도 인용). 한 전직 팔란티어 FDE는 업무 시간의 최대 절반이 출장이라고 묘사. [2차] — https://www.simpliaxis.com/resources/forward-deployed-engineer-burnout , https://fde.academy/blog/what-are-the-biggest-risks-forward-deployed-engineers-face
- 명세서(spec)를 주는 사람이 없어 범위가 계속 늘어나는 문제(scope creep)를 스스로 감당해야 함. [2차] — 위 같은 출처
- 공고상 출장 비율: Databricks 20%, OpenAI Deployment Lead 25~50%, 팔란티어 정부 부문 Deployment Strategist 최대 75%. [확인] (3-3장 출처 참고)

### 7-3. 비판 — "확장되지 않는다", 서비스 마진
- **마진 문제:** 전통적 서비스 회사의 매출총이익률(gross margin)은 30~40%, 소프트웨어 회사는 70~80% 이상. FDE에 의존하면 소프트웨어가 아니라 서비스 회사처럼 보일 수 있음. 고객 1곳엔 FDE 1명이 가능해도 1만 곳이면 모델이 무너진다는 비판. 반론: 매 프로젝트를 템플릿·플랫폼으로 재사용해 다음 배포를 더 싸게 만들면 확장 가능. [2차: 의견 글] — https://fourweekmba.com/the-limits-of-forward-deployment-engineering/ , https://www.n47.com/insights/the-forward-deployed-engineer-dilemma
- **매출 회계 논란:** 일부 'AI 플랫폼' 회사가 FDE 서비스 매출을 소프트웨어 반복매출(ARR)처럼 잡아 기업가치를 부풀린다는 비판("FDE 버블"). 소프트웨어는 규모가 커질수록 공급 비용이 싸져야 하지만 사람 기반 매출은 그렇지 않다는 기준을 제시. [2차] — https://valueaddvc.com/pulse/fde-bubble-enterprise-ai-take-2026 , https://news.crunchbase.com/venture/fde-bubble-enterprise-agentic-ai-gurtu-airrived/
- **"이름만 바꾼 컨설팅" 비판:** a16z 톰 홀랜즈는 팔란티어가 지위가 낮던 솔루션·통합 엔지니어에게 새 직함을 붙였다고 설명. KDnuggets는 "AI 시대 최고의 신직업인가, 이름만 바꾼 컨설팅인가"라고 질문. 요즘IT는 "FDE를 채용한다는 국내 기업 상당수가 사실상 SI를 채용하고 있다"고 지적. [2차] — https://a16z.com/forward-deployed-job-titles/ , https://kdnuggets.com/forward-deployed-engineer-ais-hottest-new-career-or-consulting-with-a-better-title , https://yozm.wishket.com/magazine/detail/4047/
- **엔지니어들의 기피:** The Pragmatic Engineer(게르게이 오로스)는 WSJ를 인용해 "회사는 FDE를 원하지만 엔지니어는 관심이 적다"고 보도. 한 채용 담당자는 시장의 약 10%만 이 역할을 원한다고 추정. FDE로 간 엔지니어 두 명은 실제 일이 거래 성사를 돕는 '세일즈 엔지니어'에 가깝고 플랫폼에 기여하지 못한다고 말함. 또 새 FDE 직무가 AI 제품을 만드는 조직과 분리되어 솔루션 아키텍트·컨설턴트와 구분이 안 되어 간다고 지적. [2차] — https://blog.pragmaticengineer.com/is-the-fde-role-becoming-less-desirable/ , https://blog.pragmaticengineer.com/the-pulse-forward-deployed-engineering-heats-up-again/
- **대부분 스타트업엔 맞지 않을 수 있음:** 팔란티어 출신 VC는 팔란티어식 FDE가 초기 스타트업 대부분에는 맞지 않는다고 주장. 플라이브리지(Flybridge)는 "스타트업의 95% 이상이 FDE 역할을 완전히 잘못 이해한다"는 글을 게재. First Round Review "Do you really need a forward deployed engineer?" [2차] — https://www.flybridge.com/ideas/the-bow/why-95-of-startups-get-the-forward-deployed-engineer-role-completely-wrong , https://review.firstround.com/do-you-really-need-a-forward-deployed-engineer/
- **자동화 위협:** 구글이 FDE가 하던 작업 일부를 자체 도구 내 AI 에이전트로 자동화하려 한다는 보도(The Information 인용). [2차] — https://aiweekly.co/node/10497
- **팔란티어 '컨설팅 회사' 비판:** 공동창업자 조 론스데일(Joe Lonsdale)이 "팔란티어가 컨설팅 회사라는 비판은 사실에 근거한 관찰이었다"는 취지로 말했다는 보도. [미확인: 원문 미확인]

### 7-4. 옹호 논리
- a16z: 마진을 내주고 해자(moat)를 얻는 거래. — https://a16z.com/services-led-growth/
- 팔란티어: 서비스처럼 보이는 일을 '제품 발견'으로 재정의(산카르). — https://hub.baai.ac.cn/view/54789
- OpenAI: 서비스 매출을 피하고, 현장에서 배운 것을 제품·플레이북으로 바꿔 엔지니어 없이도 되게 만드는 것이 목표. — https://explainx.ai/blog/openai-forward-deployed-engineering-colin-jarvis-deployment-gap-codex-2026

---

## 8. 백과사전 작성자를 위한 메모
- 원문 확인이 막힌 곳: a16z.com, fortune.com, newsletter.pragmaticengineer.com (세션 네트워크 제한). 이 출처의 문장은 검색 요약 기준이다.
- 숫자는 "약", "보도에 따르면"을 붙여 쓰고, 채용공고 증가율은 하나만 고르기보다 "조사 기관에 따라 수백~1,000% 이상"처럼 범위로 쓰는 것을 권장.
- 15세 독자용 비유 후보(사실이 아니라 서술 제안): "본사 연구실이 아니라 고객 회사에 출근하는 개발자", "AI라는 엔진을 실제 자동차에 달아 주는 정비사 겸 설계자".
