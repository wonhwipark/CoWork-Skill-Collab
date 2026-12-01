# Issue Analyzer 선행 원인 분석 R1 · GPT 판정

2026-12-02 KST · Work **ISSUE-ANALYZER-20261114-001** · REQ-L1-ISSUE-ANALYZER-SOURCE-MAP-RCA-R1-20261202 · 요청 rev 1

## 판정과 진행 조건

**Claude 독립 정적 리뷰 완료 및 영수증 정합성 PASS. 설계 r0001 판정은 REVISE예요.** 상태 역추적, 기존 Source Map 읽기 전용 사용과 code-analyzer 보강, 결정형 처리 우선 방향은 수용해요. r0001에는 로그 캡처의 빌드 증거를 조회 요청에 고정하는 조건과, 그 증거가 없을 때 판정을 강등하는 규칙이 빠져 있어요.

- **G0 읽기 전용 확인은 가능해요.** 활성 Issue Analyzer/파서/Analyzer 지문과 기존 결과, 캡처와 빌드 증거, peer 연결 필드, 기존 Reader/ACL과 토큰 계측 가능성을 확인하는 범위예요. 실제 업무 G0 결과는 미확인이에요.
- **G1~G3 및 제품 적용 판단은 보류해요.** B1을 우선 수정하고 M1~M5와 관련 반례를 r0002 설계 및 수락 조건에 반영해요. M6은 효과 시험 표본을 고정하기 전에 반영해요. 호스트 실제 실행·Qwen 효과·운영 설치는 미검증이에요.
- Claude 결론은 **조건부 진행**이며 지적은 **BLOCKING 1 · MAJOR 6 · MINOR 7**이에요. 리뷰 실행 완료와 설계 게이트 미통과는 각각 기록해요.

## 결과와 영수증 대조

| 항목 | 확인 결과 |
|---|---|
| 요청·입력 | REQUEST·SOURCE_PIN과 Commit A의 ZIP이 검증 시점 main에 같은 바이트로 남아 있어요. ZIP **56,171 bytes**, CRC 및 manifest 원본 4개 일치. 동봉 설계와 Work r0001의 SHA-256도 일치했어요. |
| 승인·준비·실행 | APPROVAL_SIG payload·READY의 요청/ZIP SHA-256과 pinned commit이 일치해요. Git 이력에서 PIN → APPROVAL_SIG → READY → DISPATCH → 결과 → 영수증 순서를 확인했어요. 독립적인 서명 암호 검증은 미수행이에요. |
| 결과·영수증 | 요청 ID·rev 1·ZIP SHA-256·단일 처리 키가 DISPATCH_1, REVIEW_RESULT_1, RECEIPT_1에서 일치해요. 결과 COMPLETED, 영수증 ok=true, watcher 0.2.35, Windows STATIC_ONLY예요. |
| 비용 | **$0.24는 사용자가 전달한 완료 알림 표기**예요. 공개 영수증과 dispatch에 금액 필드가 없어 금액 자체는 독립 확인되지 않았어요. |

[REQUEST](https://github.com/wonhwipark/CoWork-Skill-Collab/blob/363174f6b3167d5d39b903fe04adae2daa00cdcd/collab/requests/REQ-L1-ISSUE-ANALYZER-SOURCE-MAP-RCA-R1-20261202/REQUEST.md) · [SOURCE_PIN](https://github.com/wonhwipark/CoWork-Skill-Collab/blob/bd490e3cbcb1fbe85bb7539be698041dea11ec16/collab/requests/REQ-L1-ISSUE-ANALYZER-SOURCE-MAP-RCA-R1-20261202/SOURCE_PIN.json) · [READY](https://github.com/wonhwipark/CoWork-Skill-Collab/blob/0037f7c1f230d65b973bc55e025e6bb885f5a36a/collab/requests/REQ-L1-ISSUE-ANALYZER-SOURCE-MAP-RCA-R1-20261202/READY.md) · [DISPATCH](https://github.com/wonhwipark/CoWork-Skill-Collab/blob/44da617fbd1c4d6b7d1e287edb25c2fc9d7d2d1e/collab/dispatch/REQ-L1-ISSUE-ANALYZER-SOURCE-MAP-RCA-R1-20261202/DISPATCH_1.md) · [Claude 결과](https://github.com/wonhwipark/CoWork-Skill-Collab/blob/96ce759ff84a37555ae038d66d252aa87dffe947/collab/reviews/REQ-L1-ISSUE-ANALYZER-SOURCE-MAP-RCA-R1-20261202/REVIEW_RESULT_1.md) · [영수증](https://github.com/wonhwipark/CoWork-Skill-Collab/blob/e44a501b682d872e9ec30609ab65f649bca265dc/collab/receipts/REQ-L1-ISSUE-ANALYZER-SOURCE-MAP-RCA-R1-20261202/RECEIPT_1.md)

| 고정 원본 | SHA-256 |
|---|---|
| r0001 설계 | 6c39fa47338bd43978d050e2bb8e2d82587a2765d9608384798c6688851744b5 |
| 리뷰 ZIP | bb700268f74bd6238b0364dd704adf70cf05f405f500cea9250df2d866dac3a4 |
| Claude 결과 | bc2cd89884787332ad762395c04315efa998a3b6a53769855914896ed2e30eee |
| 영수증 | ccb52f683ab6e443bc447f77108e1fcd416843feb2accbe4f688bba3f5cefb38 |

## 지적별 판정과 r0002 수락 조건

| 지적 | GPT 판정 | 반영할 조건과 검증 |
|---|---|---|
| **B1 빌드 연결·확정 강등** | **수정 수용 · 선행 차단** | 캡처 헤더 또는 해당 로그 해시에 연결된 수집·빌드 영수증에서 실제 source revision·실효 target/build를 입증한 뒤 같은 값으로 Map을 질의해요. 빌드가 미확인·불일치면 해당 Map 조회·행 채택을 차단해요. 대조 코드의 실효 빌드가 증명되지 않으면 논리상 가능한 경로는 가설로만 보존하고, 결정형 판정이 원인 확인을 막아요. 빌드 누락·빌드 불일치 입력 각각에서 Map 근거 확정과 원인 확인 0건을 검증해요. |
| **M1 peer Stack 누락** | 수용 | G0에서 shared TX owner·handover/grant·교차 IPC 등 실제 파서 필드를 확인해요. 허용 범위에서 peer를 후보로 발견할 수 있게 하고, 동일 실행·자원 연결 증거가 확보되면 원인 경로에 포함해요. 필드가 비면 peer 미확인으로 보고하고 전체 사례 분모에 유지해요. 연결 필드 유무, 동일 ID를 쓴 타 Stack 반례를 함께 시험해요. |
| **M2 관측 위반과 실제 원인 시점** | 수정 수용 | 관련 상태의 마지막 입증 정상 L과 최초 관측 위반 V의 우선관계가 확인되면 그 상태의 이상 전이 후보 구간을 (L, V]로 보고해요. 선행 원인의 시점은 인과 증거로 따로 판정해요. L이 없거나 두 사건의 순서를 입증하지 못하면 구간 경계 미확인을 명시해요. 중간 상태 쓰기 미로깅 변형에서 관측 위반과 결측을 남기고 원인 확정 승격 0건을 검증해요. |
| **M3 정상 변형** | 수정 수용 | 적용 범위가 입증된 규칙으로 위반을 판정해요. 단일 성공 로그에서만 얻은 경로는 관측 정상으로 표시해요. 취소·재시도·동시 전환 합성 사례를 추가하고 공식 불변 조건과 정상 경로 편차를 구별하는 시험을 넣어요. |
| **M4 경량 LLM 예산** | **수정 수용** | 호출당 상한과 단계 누적 상한을 구분하고 8,192는 단계 전체의 제안값으로 고정해요. 매 호출의 시스템·도구·재전송·출력 예약을 합산해요. pin·범위·누락·필수 증거 식별자를 먼저 확보하고 비필수 코드 anchor → Map 행 → 중복 로그 행 순으로 줄여요. 필수 근거도 담기 어려우면 결정형 결과를 반환해요. Source Map 파일럿 §6의 4,096 수치는 합성 I/O **바이트** 예산이며, Envelope §2의 4,096은 **실측 토큰** 상한이에요. G0에서 실제 tokenizer와 초과 입력 감축 경로를 확인해요. |
| **M5 로그·코드의 지시문** | 수용 | 로그와 코드 텍스트는 데이터로 전달해요. 모델은 기존 권한·scope·pin 안에서 결정형 도구가 열거한 조사 후보 ID만 선택할 수 있어요. 실행 전 권한·예산·대상 일치를 다시 확인하고 벗어난 조사 요청은 실행하지 않아요. 지시문처럼 보이는 합성 로그/주석에서 범위 밖 도구 호출 0건을 검증해요. |
| **M6 효과 검증과 누설 방지** | **수정 수용** | 연결 수락 사례와 별도 holdout을 구분하고, 양성·정상·반례·stale/variant 유형별 최소 분모와 미확인 처리 규칙을 사전 고정해요. 동일 사례 내 Map 켜짐/꺼짐의 쌍 차이를 계산하고 Procedure 제공 여부가 다른 사례군은 따로 보고해요. 판단에 쓰는 Map과 코드에는 실패 실행의 수정 전 고정 소스와 빌드만 적용해요. 0건은 반드시 0/n으로 보고해요. 예를 들어 독립 10건에서 오탐 0건이면 일측 95% 이항 상한은 약 25.9%로, 확대 안전성을 단정하기 어려워요. |
| **m1 증거 ID** | 수용 | 기존 로그 식별 방식 우선으로 캡처 해시·원본 offset·동일 레코드 내 하위 순번을 고정하고 같은 입력과 파서에서 재개/재실행 동일성을 시험해요. |
| **m2 조회 횟수와 재개 pin** | 수용 | 세 가지 조회 유형 중 작업당 필요한 질의를 순차 최대 두 개 사용해요. 같은 pin을 기존 증거/영수증에서 재사용하고 재개 시 ACL과 pin 가용성을 재검사해요. |
| **m3 모델 입력 절단** | 수정 수용 | Reader가 반환한 상태·잘림과 소비 과정에서 추가 생긴 잘림을 별도 기록해요. 필수 근거가 잘리면 Issue Analyzer 판정도 범위 제한·미확인으로 낮춰요. |
| **m4 원인 확인 주체** | 수용 | 결정형 조건에 동일 실행의 갱신·소비·전파 근거와 대안 목록별 배제 증거를 넣어요. 배제 근거가 부족하면 후보로 남기고 필요한 현장 확인을 지정해요. |
| **m5 기계 판정 필드** | 수정 수용 | 실제 기존 Workflow가 수용하는 출력 계약을 G0에서 확인해요. 지원되면 기존 선택 부록에 기계 판정과 증거 ID를 연결하고, 호환성이 미확인이면 일반 보고서와 미확인 상태를 유지해요. |
| **m6 MD 관계 fallback** | 수용 | Map 조회 실패 시 MD 관계 데이터로 대체하는 경로를 막아요. 검증된 정상 Procedure의 참조와 승인된 동일 빌드 원문 확인은 각각 기존 역할대로 사용해요. |
| **m7 사용자 보고의 등급** | 수용 | 업무 GPT 이관 및 증상 시각 확인은 사용자 관찰로 표기해요. 활성판과 로그 결과의 실행 사실은 G0의 지문과 기존 영수증을 받아 검증해요. |

## 아키텍처와 독립 리뷰 범위

- 아키텍처 r0004는 리뷰 ZIP에 포함됐고 CoWork 정본과 L1Work 미러의 blob이 일치해요. Claude는 00~03절을 읽지 않았으므로 **독립 AR01~AR10은 PROVIDED_NOT_READ**예요.
- GPT는 고정 HTML 00~03절과 Map 파일럿 r0005 §§2·5·6·7, Updater 실행 참조서 §§1·2·5·6을 대조했어요. 업무 GPT의 수동 전달, 로컬 Agent 실행, 기존 Reader의 인가된 읽기, Map 소유권, code-analyzer의 사실 추출이라는 설계 역할은 일치해요. 실제 활성 인터페이스, 권한, coverage와 회귀는 G0 및 수락 시험에서 확인해요.
- **다음 한 행동:** B1을 필수 판정 규칙으로 삼고 위 수용 조건을 r0002 설계에 반영해요. 기존 Work와 같은 승인 경로를 사용해요.

[통합 아키텍처 r0004](https://github.com/wonhwipark/CoWork-Skill-Collab/blob/fdf8f332b8fd0b155dc10d60725b3f01f8cad60e/collab/projects/COWORK-SKILL-DISCOVERY-20261112-001/CoWork_L1_Integrated_Architecture_20261125_KST.html) · [Source Map r0005](https://github.com/wonhwipark/L1Work/blob/5e85d64a95a34e95dc34e9fe581d45f9ac3c1d50/handoffs/L1_SOURCE_MAP_EXTRACTION_PILOT_HANDOFF_r0005_20261130_KST.md#작은-문맥-예산에서의-근거-선택) · [Updater 실행 참조서](https://github.com/wonhwipark/L1Work/blob/5e85d64a95a34e95dc34e9fe581d45f9ac3c1d50/handoffs/L1_KNOWLEDGE_UPDATER_QWEN36_EXECUTION_REFERENCE_r0005_20261128_KST.md)
