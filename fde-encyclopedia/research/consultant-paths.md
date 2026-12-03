# 컨설턴트 출신(비개발자)을 위한 FDE 인접 직무 리서치

- 작성일: 2026-12-03
- 대상 독자: 글로벌 전략컨설팅 8년(Manager/Principal), 국내 대기업 구매팀 2년, 초기 스타트업 전략 2년(총 12년), 코딩 경험 거의 없음
- 조사 방법: 웹 검색 결과 스니펫 기반. 이 세션에서는 openai.com, jobs.lever.co, databricks.com 직접 접속이 네트워크 정책으로 차단되어 공고 원문을 열람하지 못함. 따라서 아래 사실은 검색엔진이 제공한 공고 발췌·집계 사이트 기준이며, 원문 대조가 안 된 항목은 [미확인]으로 표시함.
- 채용 공고는 수시로 마감·변경되므로 지원 전 반드시 원문 재확인 필요.

---

## 1. AI 기업의 "Deployment Strategist"형 직무 (코드를 주업으로 하지 않는 FDE 짝꿍 역할)

### 1-1. Palantir — Deployment Strategist ("Echo")

- Palantir 내부에서 FDSE(엔지니어)는 "Delta", Deployment Strategist는 "Echo"로 불리며, Delta는 기술 구축을, Echo는 고객의 미션·이해관계자·도입(adoption)·운영을 책임지는 짝으로 설명됨. 출처는 채용 코칭·리크루터 블로그이며 Lever 공고에 팀명 "Echo"가 표기됨. https://www.paraform.com/blog/forward-deployed-engineer-vs-deployment-strategist , https://www.scaler.com/topics/fde-vs-fdse-vs-deployment-strategist/
- 서울 Deployment Strategist 공고(Echo, Full-time, Hybrid): 고객의 데이터 니즈 파악, 솔루션 도출, 사용자에게 새 워크플로 교육. https://jobs.lever.co/palantir/2e193bdf-e668-49c1-ba32-66cc1aa131a4 , https://builtin.com/job/deployment-strategist/9562584
- 서울 공고 요건(검색 발췌):
  - "Ability to read, write, and speak fluent business Korean and English is a requirement." (필수) https://jobs.lever.co/palantir/2e193bdf-e668-49c1-ba32-66cc1aa131a4
  - "Experience with programming, scripting or statistical packages (e.g. Python, R, Matlab, SQL) is a plus." → 코딩은 필수 아님, 우대 사항. 같은 출처
  - "Extraordinary ability to take on open-ended problems in unstructured environments." 같은 출처
  - "Ability to travel 25 – 75% required." 같은 출처
- 주의: 일부 서울 공고(Built In, Wanted)는 entry level 또는 "2026년 또는 2027년 졸업 예정자" 조건이 붙은 New Grad 공고임 → 12년차에게는 경력직(Experienced) 공고를 따로 찾아야 함. https://builtin.com/job/deployment-strategist/9562584 , https://www.wanted.co.kr/wd/391563
- "Deployment Strategist - Korea Forward Deployed" 공고: 미국 정부(US Government) 업무 지원용이며 근무지는 서울, 온사이트. "Although this position is in support of our US Government work, this role is located in Seoul, South Korea." 보안 인가(security clearance) 취득 가능 여부를 묻는 문항이 있음. https://jobs.lever.co/palantir/1a53939d-8ffa-4570-b31a-6d0bc53fdb59 , https://jobs.recruiter.com/jobs/11921380873-deployment-strategist-us-government-korea-forward-deployed
  - 한 집계 사이트는 SOFA(주한미군지위협정) 기준 배치 준비가 필요하다고 기재. [미확인] https://startup.jobs/deployment-strategist-korea-forward-deployed-palantir-5900823
  - 보수: 집계 사이트에 USD 110k–170k + Equity로 표기. 미국 기준 밴드일 가능성 높음. [미확인] https://jobs.rre.com/companies/palantir-technologies-2/jobs/41104506-deployment-strategist-korea-forward-deployed
  - 이 공고의 한국어 요건 여부는 검색으로 확인되지 않음. [미확인]
  - 독자 관점: 미국 시민권/보안 인가가 사실상 전제일 수 있어 한국 국적 컨설턴트에게는 일반 서울 Commercial 공고가 현실적. [추론]
- 면접: 지원서 → 리크루터 → 온사이트(약 45분 technical comprehension + 45분 decomposition) → 하이어링 매니저. Decomposition(문제 분해) 라운드가 핵심 필터로 묘사됨. 기술 라운드는 SQL과 유사한 "가상의 쿼리 언어"를 즉석에서 익히는 형식이라는 후기 있음. 케이스 인터뷰 습관(묻지 않은 시장규모 추정부터 하기)이 감점 요인이라는 경고도 있음. 출처는 Glassdoor 후기와 코칭 사이트라 [미확인] 수준. https://www.glassdoor.com/Interview/Palantir-Technologies-Interview-E236375-RVW101096489.htm , https://www.tryexponent.com/guides/palantir-deployment-strategist-interview , https://prepfully.com/interview-guides/palantir-deployment-strategist

### 1-2. OpenAI / OpenAI Deployment Company

- 정확히 "Deployment Strategist"라는 OpenAI 공고는 검색되지 않음. 가장 가까운 직무:
  - **Forward Deployment Strategy and Operations** (샌프란시스코, 2026-10 게시): GTM 리더십·FDE 조직과 함께 고객의 프로덕션 도달을 돕는 상업·운영 판단 중심 역할, 보수 USD 293k–325k (검색 발췌). https://openai.com/careers/forward-deployment-strategy-and-operations-san-francisco/
  - **AI Deployment Manager** (NYC/SF/London/US Remote): "specialist post-sales enablement role"로 OpenAI 제품군의 도입·활성화 서비스 제공. Pilots 변형은 "structured, time-bound enterprise AI pilots from initial scoping through final executive readout"을 리드. 요건은 ChatGPT·Agents 제품 숙련도와 데이터 접근·통합·배포 제약을 추론할 기술적 소양. https://openai.com/careers/ai-deployment-manager-new-york-city/ , https://openai.com/careers/ai-deployment-manager-pilots-nyc-new-york-city/
  - AI Deployment Manager SF 보수: 집계 사이트 기준 USD 190k–240k + Equity(6개월 이상 지난 게시물). [미확인] https://jobs.thrivecap.com/companies/openai/jobs/66350663-ai-deployment-manager-san-francisco
  - Manager, AI Deployment Engineering(Enterprise)은 "Solutions Architecture, AI deployment, forward-deployed engineering, professional services, technical consulting" 팀 리딩 경험을 요구. https://openai.com/careers/manager-ai-deployment-engineering-enterprise-san-francisco/
- **서울 공고**(OpenAI 커리어 사이트, 마감 여부 미확인): Strategy & Operations Lead (Korea), Partner Director (Korea), Enablement Lead (Knowledge Work), Manager AI Deployment Engineering (Korea), Applied AI Architect, AI Success Engineer, Solutions Engineer, Forward Deployed Engineer 등. 비개발 컨설턴트에게는 Strategy & Operations Lead, Partner Director, Enablement Lead가 가장 근접. https://openai.com/careers/strategy-and-operations-lead-korea-seoul-south-korea/ , https://openai.com/careers/partner-director-korea-seoul-south-korea/ , https://openai.com/careers/enablement-lead-knowledge-work-seoul-south-korea/
- **OpenAI Deployment Company (DeployCo)**: 2026-05-11 출범, FDE를 고객사에 상주시키는 모델. 첫 인수 대상 Tomoro로 약 150명의 "Forward Deployed Engineers and Deployment Specialists" 확보, 이후 Northslope 인수 발표. 초기 투자 40억 달러 이상, 투자자에 Bain & Company, Capgemini, McKinsey 포함. https://openai.com/index/openai-launches-the-deployment-company , https://axios.com/2026/07/08/openai-deployment-company-northslope-acquisition , https://www.ciodive.com/news/openai-deployment-company-4-billion-ai-consulting-integration/819942/
  - "Deployment Specialist"라는 직함이 비엔지니어 트랙으로 존재함을 시사하나, DeployCo 자체의 공고 요건은 확인 못 함. [미확인]

### 1-3. Anthropic — Applied AI 조직

- "Deployment Strategist"라는 정확한 직함은 검색되지 않음. [미확인]
- **Engagement Manager, Applied AI** (SF/NYC): 기본급 USD 200k–300k, 출장 25–50%, "5+ years of experience in technical program management, engagement management, or delivery leadership". 규제 산업 경험, 고객사 상주 엔지니어로 구성된 딜리버리 팀 관리 경험 요구. → 컨설팅 Manager/Principal 경력과 가장 직접 맞닿는 직무. https://www.builtinsf.com/job/engagement-manager-applied-ai/7884796 , https://job-boards.greenhouse.io/anthropic/jobs/5017903008
- **Technical Deployment Lead** (뮌헨): "Background at a Forward Deployed Engineering company or professional services and consulting firms." https://www.anthropic.com/careers/jobs/4985877008 [원문 대조 미확인]
- **AI Deployment Specialist, Beneficial Deployments**: 비영리·공익 분야 배포 지원, 경력 연수는 내부 레벨에 따름. https://www.indexventures.com/startup-jobs/anthropic/ai-deployment-specialist-beneficial-deployments/
- **GTM Strategy & Operations, FDE**: 공고 존재(Index Ventures 게시)만 확인, 세부 요건 미확인. [미확인] https://www.indexventures.com/startup-jobs/anthropic/gtm-strategy-operations-fde/
- **Applied AI Architect (구 Solutions Architect)**: 3–5년 이상 고객 대면 기술 직무, Python, 프롬프트 엔지니어링·평가(eval) 프레임워크 요구. 미국 Commercial USD 240k–315k, 런던 £150k–170k. → 비개발자에게는 진입 장벽 높음. https://builtin.com/job/solutions-architect-applied-ai-commercial/9090618 , https://jobs.generalcatalyst.com/companies/anthropic/jobs/76428236-applied-ai-architect-industries
- **서울 오피스**: 2026-06 개소, 대표 최기영(KiYoung Choi), 정부·공공 부문 공략. 서울 공고로 Applied AI Architect, GTM Recruiter, External Affairs, Compute Country Lead 확인. https://anthropic.com/news/seoul-becomes-third-anthropic-office-in-asia-pacific , https://en.sedaily.com/technology/2026/06/18/anthropic-opens-korea-office-targets-government-and-public , https://www.indexventures.com/startup-jobs/anthropic/applied-ai-architect-5/
- Anthropic의 Claude Frontier Academy: 1억 달러 투자, 2027년 말까지 "Frontier Deployed Engineers" 1만 명 양성 목표, 첫 코호트에 Accenture·Bain·Deloitte·McKinsey 등 엔지니어 포함. https://www.mckinsey.com/about-us/overview/alliances/alliances-blog/mckinseys-quantumblack-engineers-join-anthropics-claude-frontier-academy

### 1-4. Databricks — Deployment Strategist

- 역할: "product manager for the field". 발굴(discovery)부터 프로덕션 출시·도입까지 기술·제품 방향 소유, 파일럿 MVP 정의, 엔지니어용 PRD 작성, FDE와 함께 기술 discovery 리드, $10M+ 규모 문제의 비즈니스 가치 정량화. https://www.databricks.com/company/careers/professional-services-operations/deployment-strategist-8463063002 , https://builtin.com/job/deployment-strategist/9127007
- 요건: "2+ years as a Deployment Strategist OR 2+ years at a high-growth startup in a builder or founder capacity" 또는 "5+ years in a senior, client-facing product or delivery role at a top-tier tech company or consultancy". → 톱티어 컨설팅 경력이 명시적 진입 경로. 같은 출처
- 출장 25–50%. 오스틴 원격 중급 레벨 USD 186k–256k. https://www.builtinaustin.com/job/deployment-strategist/9268525
- 산업 특화 변형: Sr. Deployment Strategist (FDE) – Manufacturing & High Tech. https://www.databricks.com/company/careers/professional-services-operations/sr-deployment-strategist-fde---manufacturing--high-tech-8687861002

### 1-5. Sierra — Strategist, Agent Development (Agent Strategist)

- Agent Product Manager·Agent Engineer와 짝을 이뤄 하루 수천 건 고객 대화를 처리하는 AI 에이전트를 스코핑·구축·출시. 파일럿에서 프로덕션까지 책임. https://startup.jobs/agent-strategist-sierra-9763399 , https://jobs.thrivecap.com/companies/sierra-2-90e5d64d-40bb-415e-bbca-4108552c8ee9/jobs/52580191-strategist-agent-development
- 산업별 변형(Retail, TMT, Public Sector, Travel·Hospitality, Healthcare) 및 MBA 2027 졸업자 트랙 존재. https://jobs.thrivecap.com/companies/sierra-2-90e5d64d-40bb-415e-bbca-4108552c8ee9/jobs/96458128-strategist-agent-development-mba-grad-2027
- 신규 에이전트의 평가(evaluation)·품질 기준을 정의하고 지표로 주간 개선을 이끎. 시드니 공고는 eval 프레임워크, RAG, 프롬프트 엔지니어링 등 프로덕션 LLM 에이전트 배포 실무 경험을 요구. https://4dayweek.io/job/strategist-agent-development-at-sierra-48945c68 [원문 대조 미확인]
- 보수: USD 200k–290k(SF/NY), 다른 공고는 150k–300k + Equity. 집계 사이트 기준. [미확인] https://jobs.thrivecap.com/companies/sierra-2-90e5d64d-40bb-415e-bbca-4108552c8ee9/jobs/92030327-strategist-agent-development-tech-media-telecom
- Strategist Lead(전략가 팀 관리) 공고도 존재 → 시니어 컨설턴트에게 적합한 레벨. https://4dayweek.io/job/strategist-lead-agent-development-at-sierra-b78a3b88

### 1-6. Decagon — Agent Product Manager (참고: Sierra 경쟁사)

- Senior Agent Product Manager, Strategic: "8+ years of relevant experience. This includes ... Senior manager or equivalent at a top-tier consulting or other professional services firm." 기본급 USD 240k–285k. → 독자 프로필(8년 컨설팅, Manager/Principal)과 문구상 거의 정확히 일치. https://www.tealhq.com/job/senior-agent-product-manager-strategic_7ea1a33352bf36af50343bd6685a475fdf40d , https://www.indexventures.com/startup-jobs/decagon/senior-agent-product-manager-strategic-1/
- 다른 APM 공고: 4+년(PM, engagement manager, consultant, founder 등), 중급 USD 150k–200k. https://www.mindtheproduct.com/jobs/listing/agent-product-manager-46aa13d4c59619dd/

### 1-7. Scale AI — Strategic Projects Lead

- 팀별로 요건 상이. Enterprise Evaluations: "5+ years in a high-stakes operational role at a fast-growing tech company, management consulting, or investment banking", 0→1 프로젝트 경험. https://www.indexventures.com/startup-jobs/scale/strategic-projects-lead-enterprise-evaluations/
- Generative AI 일반: 운영·컨설팅 경험 우대. https://builtin.com/job/strategic-projects-lead-generative-ai/8580247
- Coding 트랙은 SQL·Python 필요. https://www.monster.com/job-openings/strategic-projects-lead-coding-san-francisco-ca--d97e1d32-1c7e-4898-91f5-141ffb7cff98
- 기본급 USD 112k–189k (SF/NY/Seattle). https://job-boards.greenhouse.io/scaleai/jobs/4282118005
- 독자 관점: 레벨·보수가 12년차 시니어에게는 낮은 편. [추론]

### 1-8. Harvey — Legal Engineer

- JD 또는 동등 법률 자격 필수 → 법조인 출신 대상이라 독자에게는 해당 없음. 다만 "도메인 전문가 + AI 배포" 모델의 대표 사례. https://builtin.com/job/legal-engineer-house/9778980
- 보수: NY Legal Engineer (Litigation/Regulatory) USD 220k–320k + Equity, Custom Solutions USD 170k–240k. https://www.harvey.ai/company/careers/e8dbf438-3086-42af-810e-4f4459cf7400
- "Strategic Business Development" 직함 공고는 검색되지 않음. [미확인]
- 시사점: 구매 도메인 경력은 "Procurement Engineer/Consultant" 형태로 같은 공식을 적용할 수 있음(4장 참조).

### 1-9. 기타 "Forward Deployed Strategist" 공고 패턴

- 스타트업 공고: "3–5 years of experience in top-tier strategy consulting (McKinsey, BCG, Bain) or equivalent strategy/BizOps role at a growth-stage startup". https://www.tealhq.com/job/forward-deployed-strategist_7ea1a5f379b79d12e38dbd001522eea61ba5a
- 다른 공고: "2+ years at MBB consulting, or 4+ years at Tier-2 consulting" 또는 엔터프라이즈 세일즈, Palantir 류 FD 경력 중 하나. https://careers-page.com/morgan-pinnacle-group/job/4R6Y9XW5
- 직함 변형: Forward Deployed Strategist, Forward Deployed AI Strategist, Deployment Strategist, Transformation Strategist, Agent Strategist. 검색 시 모두 사용 권장. https://jobs.workable.com/jobs/84e85466-578c-4676-ba32-48dc536715db.md , https://jobs.generalcatalyst.com/companies/dealops-2/jobs/90335220-forward-deployed-strategist

---

## 2. 컨설팅 펌 자체의 AI 배포·FDE 확장

- **Accenture × Google Cloud**: 2026-09-08 "Accenture Gemini Enterprise Business Group" 출범, 약 1,000명 FDE를 고객 현장에 배치, Accenture의 Google Cloud 역량 인력 약 5만 명이 뒷받침. 1,000명이 신규 채용인지 기존 인력 전환인지는 미공개. https://techcrunch.com/2026/09/08/google-cloud-races-to-catch-up-in-the-ai-deployment-wars-with-accenture-deal/ , https://www.eweek.com/news/google-accenture-gemini-enterprise-engineers/
- **Microsoft × EY**: 2026-05, 5년간 10억 달러 이상 투자해 Microsoft FDE와 EY 산업 전문가를 결합하는 이니셔티브 발표. https://www.ciodive.com/news/accenture-google-cloud-gemini-enterprise-forward-deployed-engineers/829988/ [원 보도 대조 미확인]
- **McKinsey / QuantumBlack**: QuantumBlack 약 1,700명, McKinsey AI 업무(전체의 약 40%)를 주도한다는 보도. Principal/Senior Forward Deployed Engineer 공고 운영. Wonderful과 제휴해 FDE 팀을 고객 환경에 직접 투입. https://finance.yahoo.com/news/mckinsey-pwc-heres-elite-consulting-204659893.html , https://www.mckinsey.com/careers/search-jobs/jobs/principalforwarddeployedengineer-quantumblackaibymckinsey-108547 , https://www.mckinsey.com/capabilities/tech-and-ai/our-insights/tech-forward/mckinsey-and-wonderful-team-up-to-deliver-enterprise-ai-transformation-from-strategy-to-scale
  - McKinsey 인터뷰: FDE와 컨설턴트 역할이 "kind of becoming one", "a really good consultant makes a really good forward-deployed engineer". https://www.mckinsey.com/featured-insights/mckinsey-explainers/what-is-a-forward-deployed-engineer
- **BCG X**: BCG 파트너가 "forward deployed consultants" 팀이 성장 중이라고 언급. 캠퍼스 대상 Forward Deployed AI Engineer 채용, 1년차 기본급 USD 110k–190k(4개 레벨). 보수는 2차 출처. https://finance.yahoo.com/news/mckinsey-pwc-heres-elite-consulting-204659893.html , https://managementconsulted.com/bcg-forward-deployed-ai-engineer/
- **Bain**: 2023년 OpenAI 글로벌 서비스 얼라이언스, 2024-10 확대, 2026-05-11 OpenAI Deployment Company 지분 투자. 공동 작업은 PE 고객·포트폴리오사 우선. Bain은 OpenAI Partner Network 최상위 "Elite Partner". https://www.bain.com/about/media-center/press-releases/2026/bain-company-openai-a-new-venture-to-deploy-ai-at-enterprise-scale/ , https://www.bain.com/about/partnerships-alliance-ecosystem/openai-alliance/
- **Deloitte**: 2025-12 FDE 프랙티스 명명, Open Model Engineering 프랙티스에서 오픈모델 FDE를 글로벌 채용·인증. Deloitte FDE 공고는 SQL/Python 2년+ 및 소프트웨어·데이터·고객대면 기술 딜리버리 4년+ 요구. https://www.deloitte.com/us/en/about/press-room/deloitte-open-model-engineering-practice.html , https://www.forrester.com/blogs/forward-deployed-engineers-are-the-training-wheels-for-ai-reinvention/
- **PwC**: 2026-05-04 OpenAI와 CFO 조직(계획·예측·세무) 에이전트 공동 구축 발표, 글로벌 회장이 "hundreds and hundreds of engineers" 필요 언급. https://finance.yahoo.com/news/mckinsey-pwc-heres-elite-consulting-204659893.html
- **KPMG**: 2026-09 FDE 리포트 발간(AI 파일럿-가치 간 격차 해소). https://kpmg.com/kpmg-us/content/dam/kpmg/pdf/2026/forward-deployed-engineers-ai.pdf
- **Kearney**: AI 프랙티스의 FDE 관련 발표·채용은 검색되지 않음. [미확인]
- **시장 규모**: 미국 FDE 공고 수 2023년 200건 미만 → 2025년 약 1,200건 → 2026년 1–9월 7,300건 이상(Lightcast 데이터, CNBC 인용). https://techcrunch.com/2026/07/30/forward-deployed-engineers-are-the-ai-industrys-latest-talent-obsession/ [원 보도 대조 미확인]
- 시니어 컨설턴트에게 함의: 펌 내부에서 "AI 딜리버리 리드/엔게이지먼트 리드"로 FDE 팀을 지휘하는 경로가 열리고 있으나, 시니어(Manager/Principal)용 비엔지니어 FDE 직함 공고는 이번 검색에서 구체적으로 확인되지 않음. [미확인]

---

## 3. 한국: AX 컨설팅·AX 전략 직무

### 3-1. IT서비스 3사

- **삼성SDS**: FDE를 AX 사업의 핵심 실행 조직으로 키우고 관련 인력을 200여 명으로 확대 계획. Anthropic 공인 파트너 자격 확보. https://v.daum.net/v/20260530080153883
- **LG CNS**: "오픈AI 론치 센터" 운영, 고객 현장에서 컨설팅부터 시스템 설계·인프라 구축까지 제공. 2025년 외부 인재를 영입해 "엔트루 컨설팅"을 맡겨 고객 AX 니즈 선제 발굴. https://v.daum.net/v/20260530080153883 , https://v.daum.net/v/20250217102811720?f=p
- **SK AX**: 에이전틱 AI 플랫폼 AXgenticWire 기반 확장, 머서와 조직운영 혁신 파트너십. 2026년 영업이익 29% 증가 보도. SK 계열 컨설팅사 애커튼파트너스가 AX 컨설턴트(경력) 채용. https://ceoscoredaily.com/page/view/2026062515254542364 , https://news.mtn.co.kr/article/2026111616532990087 , https://career.rememberapp.co.kr/job/posting/286869
- 국내 SI 3사 모두 OpenAI와 협력해 ChatGPT Enterprise 공급 권한 확보. https://v.daum.net/v/20260530080153883
- 3사의 "전략컨설턴트 출신 AX 전략 리드" 공식 공고 요건은 이번 검색에서 확인되지 않음. [미확인]

### 3-2. 컨설팅펌·헤드헌팅 AX 공고의 공통 요건

- PwC 코리아 경력 컨설턴트: 4년제 졸업, 관련 경력 3년+, AX 전략 컨설팅/AX 프로젝트 및 정부 AI·산업정책 사업 경험 우대. https://www.pwc.com/kr/ko/career/experienced/r260209.html
- 헤드헌팅(국내 IT 전문기업): AX 진단·전략·과제 도출·로드맵, IT·DX·AX 컨설팅 3년+, AX PoC/파일럿 기획 및 고객 커뮤니케이션. https://career.rememberapp.co.kr/job/posting/298030
- 인터엑스(제조 AI) 공고: 국내/글로벌 전략컨설팅 펌 출신의 IT/Digital/AX 전략 프로젝트 경험자를 인정 경로로 명시. https://www.wanted.co.kr/wd/400528 [공고 번호-회사 매칭 미확인]
- 파트너급 공고: AX 진단·전략·로드맵 프로젝트 수주 및 총괄 딜리버리. https://www.catch.co.kr/NCS/RecruitInfoDetails/580037
- MBA를 명시적으로 요구한 국내 AX 공고는 검색되지 않음.

### 3-3. 글로벌 AI 기업 한국 오피스

- Palantir 서울: Deployment Strategist(한·영 비즈니스 유창성 필수) — 1-1 참조.
- OpenAI 서울: Strategy & Operations Lead, Partner Director, Enablement Lead 등 — 1-2 참조. OpenAI Korea 유한회사 2025-05-14 등기, 첫 현지 채용 6개 직무. https://www.asiae.co.kr/en/article/2025052911224337658
- Anthropic 서울: 2026-06 개소 — 1-3 참조.

### 3-4. 국내 AI 스타트업

- **뤼튼 AX CIC**: B2C 본조직과 별도 운영. C레벨·AX조직·기업교육 담당자 리드 확보, 라이선스·제작비·타임라인·R/S 고려한 사업 구조 설계 인력 채용. https://www.wanted.co.kr/wd/385765 [공고 번호-회사 매칭 미확인]
- **업스테이지**: B2B/B2G 고객과 내부 프로덕트 팀 사이 AI 모델 개발 담당 — 기술 성격이 강함. https://www.wanted.co.kr/wd/362082 [미확인]
- **팀스파르타** Junior AX Consultant(사업개발), **렛서** "컨설팅 보고서가 아니라 현장에서 작동하는 것을 만드는" 실행 중심 포지션. https://inthiswork.com/?p=373568
- **채널코퍼레이션(zoyi)** AI-BPO AX Business Operation, Senior. https://jobs.lever.co/zoyi/8acdddc1-1475-4a2e-be4c-56c538d5d511
- 사이오닉에이아이의 전략/AX 직무 공고는 검색되지 않음. [미확인]

### 3-5. 국내 담론

- 인핸스 FDE 인터뷰: FDE는 "컨설턴트의 자아를 가지고 문제를 재정의하는 일", FDE를 도메인·데이터·엔지니어링 3유형으로 구분(고객 업무·도메인 분석과 프로젝트 총괄을 맡는 "도메인 FDE"). https://yozm.wishket.com/magazine/detail/3936/ [인터뷰 출처 원문 대조 미확인]
- 비판적 시각: FDE가 SI 파견 문화의 연장일 수 있다는 칼럼, "직함이 같다고 같은 직업이 아니다". https://brunch.co.kr/@ywkim36/197 , https://brunch.co.kr/@ywkim36/196
- 2026-05 NIA 이슈리포트가 FDE 모델 확산을 분석했다는 블로그 인용. [원문 미확인] https://brunch.co.kr/@juwhalee/45
- 컨설턴트→FDE/AX 전직 사례를 정량적으로 다룬 국내 언론 기사는 찾지 못함. [미확인]

---

## 4. 도메인 각도: 구매·조달 AI (독자의 구매팀 경력 연결)

- **Zip** (미국, 구매 오케스트레이션):
  - AI Solutions Consultant: 기업 구매 워크플로용 AI/LLM 에이전트의 기술 discovery·구현 리드. 미국 공고 USD 130k–150k + Equity(2026-01). https://jobs.svangel.com/companies/zip/jobs/76965287-ai-solutions-consultant , https://builtin.com/job/ai-solutions-consultant/9048857
  - **AI Agent Solutions Consultant, Procurement** (SF): "4+ years of experience implementing procurement tools", 이전 AI 경험 불필요. → 구매 도메인 + 컨설팅 인력이 바로 겨냥 가능한 대표 사례. https://www.tealhq.com/job/ai-agent-solutions-consultant-procurement_8f56cd7e-4fad-4573-8685-124bb5f07bdc
  - AI Forward Deployed Engineer(엔지니어링 중심)도 별도 존재. https://www.tealhq.com/job/ai-forward-deployed-engineer_7ea1a6cceb919402214efbd77713087a62baf
  - Zip이 계약 검토~규제 확인까지 50종 에이전트 공개 보도. https://www.tokenpost.kr/news/tech/256198
- **Omnea** (구매 플랫폼): AI Deployment Lead 약 USD 120k–170k(뉴욕 하이브리드/원격), AI 기반 구매 솔루션 설계·프로토타이핑, 미국 구현 플레이북 수립·배포팀 채용·리드. 요건에 솔루션 컨설팅·가치 엔지니어링 경험. AI Solutions Lead는 동시에 3–5개 엔터프라이즈 배포 담당. https://wellfound.com/jobs/4849906-ai-deployment-lead , https://wellfound.com/jobs/4849907-ai-solutions-lead
- **Pactum** (AI 공급사 협상 에이전트): Procurement Consultant(미국 원격, USD 100k–120k + Equity, 2026-08), Solution Consultant(US/UK). 2025년 Series C 5,400만 달러, 누적 1억 달러. https://careers.atomico.com/companies/pactum-ai-2/jobs/89788614-procurement-consultant-us , https://builtin.com/articles/pactum-raises-54m-series-c-20250610
- **GEP**: Senior GEP AI Consultant(LLM 구매 에이전트 구축), Client Solutions Architect – Agentic AI. https://builtin.com/job/senior-gep-ai-consultant/9750490 , https://jobsus-gep.icims.com/jobs/35957/client-solutions-architect-%E2%80%93-agentic-ai/job
- **Fairmarkit**: 2026-04 "Total Agentic Sourcing" 출시. 채용 공고는 미확인. https://cporising.com/2026/04/29/procuretech-pulse-april-29-2026/
- **Keelvar, Globality**: 이번 검색에서 관련 공고·소식 확인 안 됨. [미확인]
- 2026년 신규 펀딩: Lio Series A 3,000만 달러(a16z), Pivot 4,000만 달러(누적 7,000만), Didero 3,000만 달러, Magentic Series A 1,800만 달러(Felicis, 시점 미확인), Procure AI 시드 1,300만 달러(2025-11). https://techcrunch.com/2026/03/05/lio-ai-series-a-a16z-30m-raise-automate-enterprise-procurement/ , https://siliconangle.com/2026/05/21/pivot-pulls-40m-push-agentic-ai-deeper-enterprise-procurement/ , https://siliconangle.com/2026/02/12/didero-raises-30m-series-expand-agentic-ai-enterprise-procurement/ , https://dealroom.co/news/151849-magentic-lands-18m-series-a-for-agentic-procurement-ai/ , https://tech.eu/2025/11/26/procure-ai-nets-13m-to-scale-autonomous-ai-for-procurement/
  - 초기 단계 스타트업은 전담 Deployment 인력이 소수이므로 "첫 번째 배포 리드" 포지션 가능성이 있음. [추론]
- **한국**:
  - 엠로: AI 스튜디오로 소액 구매 자동화 에이전트 구현(견적요청~업체선정~발주 상신 자동), 업무 처리 시간 50% 단축 주장. 국내 최대 IT 기업 차세대 구매시스템에 공급. https://byline.network/2026/11/17-615/ , https://www.ddaily.co.kr/page/view/2025070308543137911
  - Caidentia: AI 기반 SRM 플랫폼, Gartner Supply Chain Symposium 2026 참가. https://koreaherald.com/article/10758802
  - 정부, 공공조달을 AI 제품 구매 확대 플랫폼으로 활용 계획(2026-02). https://www.koreatimes.co.kr/amp/economy/20260204/govt-to-buy-more-ai-products-using-public-procurement-as-growth-platform
- 컨설팅 관점 자료: Bain "The Rise of Autonomous, Intelligent Procurement", BCG "From AI assistance to agentic orchestration with applied AI procurement". https://www.bain.com/ko/insights/the-rise-of-autonomous-intelligent-procurement/ , https://web-assets.bcg.com/6f/04/c31eeca24f70ac87dece17fd81a2/executive-perspectives-from-ai-assistance-to-agentic-orchestration-with-applied-ai-procurement.pdf

---

## 5. 비개발 컨설턴트가 추가해야 할 역량 (공고 기준)

| 역량 | 공고 근거 | 출처 |
|---|---|---|
| SQL / Python 기초 | Palantir DS: "plus"(우대). Scale 코딩 트랙·Deloitte FDE는 필수. Anthropic Startups AA: Python | https://jobs.lever.co/palantir/2e193bdf-e668-49c1-ba32-66cc1aa131a4 , https://www.monster.com/job-openings/strategic-projects-lead-coding-san-francisco-ca--d97e1d32-1c7e-4898-91f5-141ffb7cff98 , https://builtin.com/job/startups-solutions-architect-applied-ai/8126981 |
| 프롬프트/컨텍스트 엔지니어링 | Anthropic Beneficial Deployments, Sierra 시드니 | https://www.indexventures.com/startup-jobs/anthropic/ai-deployment-specialist-beneficial-deployments/ , https://4dayweek.io/job/strategist-agent-development-at-sierra-48945c68 |
| 평가(evals)·품질 기준 설계 | Sierra: 평가·품질 바 정의, 지표로 주간 개선. Anthropic AA: evaluation frameworks | https://4dayweek.io/job/strategist-agent-development-at-sierra-48945c68 , https://builtin.com/job/startups-solutions-architect-applied-ai/8126981 |
| 제품 문서화(PRD·MVP 정의) | Databricks DS | https://builtin.com/job/deployment-strategist/9127007 |
| 데이터 접근·통합·배포 제약 이해 | OpenAI AI Deployment Manager | https://openai.com/careers/ai-deployment-manager-new-york-city/ |
| 에이전트 설계 이해 | Decagon APM: "Deep technical acumen — able to understand and shape AI agent designs" | https://www.mindtheproduct.com/jobs/listing/senior-agent-product-manager-cadf053f10fce532/ |
| 문제 분해(decomposition) | Palantir DS 면접 핵심 라운드 | https://www.tryexponent.com/guides/palantir-deployment-strategist-interview |
| 제품 숙련(Foundry 등) | Palantir 면접 준비로 Foundry 무료 체험 권장(코칭 사이트) [미확인] | https://prepfully.com/interview-guides/palantir-deployment-strategist |
| 언어 | Palantir 서울: 비즈니스 한·영 필수 | https://jobs.lever.co/palantir/2e193bdf-e668-49c1-ba32-66cc1aa131a4 |

- 국내 AX 공고는 생성형 AI·RAG·AI Agent 등 기술 이해와 고객 업무 프로세스 분석을 함께 요구하는 경향. https://career.rememberapp.co.kr/job/posting/298030
- 한 분석은 2026년 FDE 공고 약 1,000건 기준 업무 비중을 고객 대면 60%, 배포 코드 30%, 내부 10%로 추정(방법론 불명). [미확인] https://managementconsulted.com/top-ai-consulting-firms/
- **학습 기간**: 비개발 컨설턴트가 SQL/Python을 습득하는 데 걸리는 기간을 정량적으로 제시한 공신력 있는 출처는 찾지 못함. [미확인] 국내에는 FDE 부트캠프 상품(예: 패스트캠퍼스 FDE 과정)이 존재. https://fastcampus.co.kr/data_thecamp_fde2

---

## 6. 독자 프로필 기준 정리 (사실 기반 매핑, 판단은 [추론])

- 공고 문구상 독자 경력과 가장 직접 매칭: Decagon Senior APM Strategic("Senior manager ... at a top-tier consulting firm", 8+년), Databricks DS("5+ years ... at a top-tier ... consultancy"), Anthropic Engagement Manager(5+년 engagement management/delivery leadership), Scale Enterprise Evaluations SPL(5+년 management consulting). 각 출처는 1장 참조.
- 구매 경력이 차별화 포인트가 되는 직무: Zip AI Agent Solutions Consultant(Procurement), Omnea AI Deployment Lead, Pactum Procurement/Solution Consultant, 엠로 등 국내 구매 SW. 4장 참조.
- 한국 근무 전제 시 현실적 선택지: Palantir 서울 DS(Commercial), OpenAI 서울 Strategy & Operations Lead / Partner Director / Enablement Lead, Anthropic 서울(직무 확대 대기), 삼성SDS·LG CNS·SK AX(애커튼파트너스) AX 컨설팅, 컨설팅펌 AX 파트너/디렉터 트랙. [추론]
- 공통 갭: (1) SQL·Python 기초로 데이터 직접 확인, (2) LLM 에이전트 프롬프트·eval 실습 경험, (3) 슬라이드가 아닌 작동하는 데모·PRD 산출물. [추론, 5장 공고 근거]
