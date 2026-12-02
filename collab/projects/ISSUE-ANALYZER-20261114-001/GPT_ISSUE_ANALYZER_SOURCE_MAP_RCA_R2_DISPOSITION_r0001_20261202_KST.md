# Issue Analyzer 선행 원인 분석 R2 · GPT 판정

2026-12-02 KST · Work **ISSUE-ANALYZER-20261114-001** · REQ-L1-ISSUE-ANALYZER-SOURCE-MAP-RCA-R2-20261202 · 요청 rev 1 · 설계 r0002

## 판정과 진행 조건

**Claude 독립 정적 리뷰 완료·영수증 정합성 PASS. GPT는 r0002를 조건부 수용해요.** R2 지적은 **차단 0건 · 주요 4건 · 경미 9건**이에요. 로그 캡처와 실효 빌드의 결속을 검증하고 다른 빌드에서 반환된 Map 행을 모두 폐기하는 B1 본문은 수용해요. 같은 빌드에 Map이 없는 경우의 승인된 code-analyzer 직접 조회도 설계상 유효해요. 빌드 강등이 소비자에게 끝까지 보존되는 시험은 남아 있어요.

| 단계 | GPT 판정 | 진행 조건 |
|---|---|---|
| **G0** | 읽기 전용 확인 가능 | 실제 Issue Analyzer·파서·code-analyzer·Reader/ACL의 실행 지문, 캡처·빌드와 peer 연결 근거, Workflow/Kernel의 수용 규격을 확인하는 범위예요. 실제 G0 결과는 미확인이에요. |
| **G1·G2** | 보완 전 HOLD | 주요 1~3을 한 흐름으로 반영해 대안 미열거, 적용 대상 peer 미확인, 빌드 미입증의 원인 확인이 모두 0건임을 검증해요. 제품·설치본에는 기존 운영 승인과 해당 검증이 필요해요. |
| **G3·확대 판정** | 통계 계획 고정 전 HOLD | 주요 4의 동일 사례 쌍 비교, 최소 효과와 허용 열화폭, 사전 표본/불확실성 계획을 먼저 고정해요. |

## 리뷰 실행과 영수증

| 항목 | 검증 결과 |
|---|---|
| 고정 입력 | REQUEST·SOURCE_PIN·ZIP의 원격 바이트가 제출 이력과 일치. 등록된 ZIP 83,219 bytes의 SHA-256·CRC와 동봉 원본 7개를 대조했고 Work의 r0002 본문도 동일해요. |
| 실행과 수신 | PIN → 승인 서명 → READY → DISPATCH_1 → 결과 → 영수증 순서를 Git 이력으로 확인. APPROVAL_SIG payload와 READY가 고정 요청·ZIP 해시에 연결돼요. 독립 서명 암호 검증은 미수행이에요. |
| 완료 | 같은 RID·rev 1·ZIP SHA-256·처리 키를 대조. 결과 COMPLETED, 영수증 ok=true, watcher 0.2.35, Windows STATIC_ONLY. |
| 비용 | **$0.41은 사용자 수신 알림 표기**예요. 영수증과 dispatch에 비용 필드가 없어 금액 자체는 독립 확인되지 않았어요. |

[REQUEST](https://github.com/wonhwipark/CoWork-Skill-Collab/blob/90eed1ed9ce0bbfe3dfffb962ae9202b2b068770/collab/requests/REQ-L1-ISSUE-ANALYZER-SOURCE-MAP-RCA-R2-20261202/REQUEST.md) · [SOURCE_PIN](https://github.com/wonhwipark/CoWork-Skill-Collab/blob/3146696801598c3d4f64c8368dcc596473573bb3/collab/requests/REQ-L1-ISSUE-ANALYZER-SOURCE-MAP-RCA-R2-20261202/SOURCE_PIN.json) · [READY](https://github.com/wonhwipark/CoWork-Skill-Collab/blob/72a252bf49ad28ec50713d0cbacca289bea9b988/collab/requests/REQ-L1-ISSUE-ANALYZER-SOURCE-MAP-RCA-R2-20261202/READY.md) · [DISPATCH](https://github.com/wonhwipark/CoWork-Skill-Collab/blob/55658c6ab3aa8b6cba25ec52e363aa6112269bb6/collab/dispatch/REQ-L1-ISSUE-ANALYZER-SOURCE-MAP-RCA-R2-20261202/DISPATCH_1.md) · [Claude 결과](https://github.com/wonhwipark/CoWork-Skill-Collab/blob/265f02d301de2b98bd7ead57ebf1a057d6fd3d92/collab/reviews/REQ-L1-ISSUE-ANALYZER-SOURCE-MAP-RCA-R2-20261202/REVIEW_RESULT_1.md) · [영수증](https://github.com/wonhwipark/CoWork-Skill-Collab/blob/c0e635987d39aa011ae68b5a41f169a5bacc6ded/collab/receipts/REQ-L1-ISSUE-ANALYZER-SOURCE-MAP-RCA-R2-20261202/RECEIPT_1.md)

| 고정 원본 | SHA-256 |
|---|---|
| r0002 설계 | 4cd803229e1c365dce409a6ab8ca243ac5b63e1f382adc93f01f3957bb20454c |
| R2 리뷰 ZIP | 7aade826186dadc9a937385b4d1f356f16eee24cc21cbae6988794c49ff63b76 |
| Claude 결과 | e49590ab86e0f71088f51e9f7d0658b1874b9cf1d638b71c942efe99d1ee552f |
| 영수증 | 71d4e2c2a8218b7c811561eae960475c10cbdeb810c1bf4d4ad56f87fa55ce1c |

## 주요 지적 판정과 닫는 기준

| 지적 | GPT 판정 | r0003에 반영할 조건과 시험 |
|---|---|---|
| **주요 1. 빈 대안 집합** | **수용 · G1 필수** | 고정 하네스에서 대안 목록이 빈 상태에서도 원인 확인이 True인 것을 재현했어요. 적용 규칙·상태별로 검토한 결정형 필수 대안을 사용해요. 빈 목록·미열거·배제 근거 부족은 후보로 남겨요. LLM은 대안 추가 제안만 할 수 있고 필수 대안·배제 근거를 삭제하거나 판정을 승격할 수 없어요. T10에서 빈 목록과 모델의 필수 대안 누락을 검증해요. |
| **주요 2. peer 미확인 미전파** | **수용 · G1 필수** | 같은 공유 TX 자원에 영향을 줄 수 있는 peer가 미확인이면 필수 대안이 해결되지 않은 상태로 §6의 원인 확인을 차단해요. peer 비적용의 근거가 확보된 범위는 그 근거를 기록해요. 실제 거래 ID 충돌(다른 Stack·세대·자원)과 peer 필드 누락을 입력으로 넣어 T03→T10을 이어 시험해요. peer 미확인 건은 분모에 유지해요. |
| **주요 3. 빌드 강등의 소비자 전달** | **수정 수용 · G1 필수** | 사람이 읽는 보고서에도 빌드 상태·판정 상한을 항상 표시해요. 기존 기계 출력 계약이 G0에서 확인되면 선택 부록에 build_binding, grade_cap, 증거 ID를 보존하고 Workflow/Kernel의 읽기에서 함께 검사해요. 미확인·충돌·필수 필드 부재에는 확정 승격을 막아요. 지원 형식이 없는 경로는 사람용 보고를 사용해요. T01/T02 입력을 보고서·부록·소비자까지 이어 시험하고, Kernel의 기존 증거 ID와 충돌하지 않는지 확인해요. |
| **주요 4. 확대 근거와 불확실성** | **수정 수용 · G3 필수** | 5/5 탐지의 단측 95% 정확 하한은 약 54.9%, 0/10 오탐의 상한은 약 25.9%예요. 소표본은 파일럿 지속 판단에 쓰고 확대 효과는 별도 holdout에서 평가해요. 같은 실패 사례의 두 군을 짝짓고 Procedure 제공 여부는 분리해요. 관측 +5%p는 최소 효과 점추정 기준으로 두고, 쌍 차이의 사전 정의 신뢰구간 또는 적합한 쌍 검정으로 개선을 평가해요. 토큰 절감 경로는 재현율·정밀도 각각의 허용 열화폭과 신뢰수준을 표본 조회 전에 고정해요. 실패·미측정 사례와 분모를 함께 보고해요. |

양성 30건의 +5%p는 한 건 단위로 딱 맞지 않아요. 예를 들어 순증 2건은 약 6.7%p예요. 그래서 점추정치만으로 확대 조건을 충족했다고 판단할 수 없어요. 누락·오염·동일 사건 파생 표본 처리와 수정 전 source/build 고정을 평가 계획에 포함해요.

## 경미 지적 판정

| 지적 | GPT 판정 | 반영 조건 |
|---|---|---|
| **m-1 모델 요청·서술 검증** | 수용 | 모델은 불투명 조사 ID 하나를 구조적으로 반환. 복수·미등록·형식외 입력은 거부하고 후보 메타에 원문 문자열을 싣지 않아요. 최종 등급과 원인 단정 문구는 검증된 구조 결과에서 생성해요. |
| **m-2 범위 불명 상태·혼합 빌드** | 수용 | 범위를 확정할 수 없는 STALE/CONFLICT는 해당 Map 묶음 전체를 격리해요. 입증된 단일 source/build 응답만 채택해요. 빌드 라벨 누락·행 혼합·불일치 결과는 근거에서 빼고 사유·건수만 남겨요. 별도 입증된 동일 빌드의 승인 원문 대체 경계를 명시해요. |
| **m-3 새 묶음의 예산** | 수정 수용 | 올바른 빌드를 별도 근거로 고정한 새 실행에만 새 묶음 예산을 적용해요. 기존 실행의 발행 횟수는 보존하고 자동 재조회와 같은 실행의 재고정은 막아요. 총 작업 한도와 이전 응답의 감사 연결은 유지해요. |
| **m-4 생산자·유효 구간** | 수용 | 헤더 또는 캡처 해시에 결속된 빌드 영수증별 생산자·재시작/전환 구간을 고정해요. 전환으로 다른 빌드가 정상적으로 공존하는 사례와 같은 구간의 상충 증거를 각각 시험해요. |
| **m-5 실제 기한** | 수용 | 단조 시간으로 잰 전체 잔여 시간과 기존 호출 상한 중 작은 값으로 timeout을 적용해요. 늦게 온 응답은 판정에 쓰지 않아요. 두 번째 호출은 새 증거가 대안을 구별하고 남은 시간·예산이 확인될 때만 써요. |
| **m-6 시험 원본과 로그** | 수용 | 고정 하네스 11건을 GPT 환경에서 다시 실행해 PASS를 확인했어요. 이전 로그는 스크립트 SHA-256을 자체 기록하지 않았어요. 다음 로컬 수락 로그에 실제 실행 파일 SHA·결과를 함께 남겨요. |
| **m-7 관측 순서 반례** | 수용 | 별도 생산자의 비교 불가능한 위반 두 건, 시계 역전과 사건 인과가 확인된 대조를 추가해요. 전이 구간·원인 시각을 결과에서 구분해요. |
| **m-8 Issue Analyzer 역할 명시** | 수정 수용 | 관련 아키텍처 절에는 Issue Analyzer 전용 역할 카드가 없어요. 이 Work에서는 r0002 §3과 실제 G0 소비 계약을 기준으로 판단해요. 공통 아키텍처 역할표 증보는 실제 공통 책임 변경이 확인된 경우 검토해요. |
| **m-9 r0004의 링크 커밋 차이** | 증거 확인으로 종결 | CoWork fdf8f33·1aaa9b8·조회 시점 main 및 L1Work 미러의 파일이 모두 37,714 bytes 동일해요. blob f66fd8117bfb03185ab6b4cc1bc640b4eee0fd39, SHA-256 275d0695f4f00c6a87b729f9865128a2c55762efd564b6f2b43a05a9baba4b6f 일치. |

## 실제 확인 범위와 다음 행동

- Claude는 이번에 통합 아키텍처 r0004의 **00·01·01A·02·03절을 READ**로 기록했어요. AR01/02/03/05/06/07은 일치, AR04는 일치로 판정했고 Issue Analyzer 역할 명시를 제안했어요. AR08/09/10은 소비자 회귀 근거 부족으로 부분 확인이에요. 04~06절 심층 및 r0005 원문 대조는 독립 리뷰에서 미수행이에요.
- GPT는 고정 r0005에서 50관계·4,096 실제 토큰의 Reader 한도와 원문 probe 한도, 4,096 B 합성 I/O 실험을 대조했어요. 동일 해시의 로컬 합성 테스트 11건을 다시 실행했고 빈 대안·peer 미전파·출력 필드 부재를 별도로 재현했어요. 하네스 SHA-256 5effe2b19d5532fcd431744e139ba894683817d6c800a1440a52eda4f7288942. 실제 업무 호스트·Reader·Qwen의 실행 및 성능은 미검증이에요.
- 단계별 보완을 기존 Work에 적용해요. 공통 아키텍처·Source Map Envelope·Workflow/Kernel 전체 스키마 확대와 공통 통계 규칙은 범용 필요성과 실제 호환 근거가 확보되면 별도로 검토해요.
- **다음 한 행동** — r0003에 주요 1~3의 결합 차단 조건과 소비자까지 이어지는 수락 시험을 작성하고, 주요 4의 G3 통계 사전 계획을 분리해 고정해요.

[통합 아키텍처 r0004](https://github.com/wonhwipark/CoWork-Skill-Collab/blob/1aaa9b8a5927c0b0166e0d438172973c718ecad1/collab/projects/COWORK-SKILL-DISCOVERY-20261112-001/CoWork_L1_Integrated_Architecture_20261125_KST.html) · [Source Map r0005](https://github.com/wonhwipark/L1Work/blob/5e85d64a95a34e95dc34e9fe581d45f9ac3c1d50/handoffs/L1_SOURCE_MAP_EXTRACTION_PILOT_HANDOFF_r0005_20261130_KST.md) · [Updater 실행 참조서](https://github.com/wonhwipark/L1Work/blob/5e85d64a95a34e95dc34e9fe581d45f9ac3c1d50/handoffs/L1_KNOWLEDGE_UPDATER_QWEN36_EXECUTION_REFERENCE_r0005_20261128_KST.md)
