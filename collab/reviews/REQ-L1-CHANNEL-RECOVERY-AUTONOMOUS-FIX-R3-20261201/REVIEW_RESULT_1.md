---
schema: SKILL_COLLAB_REVIEW_RESULT_V1
review_id: "REQ-L1-CHANNEL-RECOVERY-AUTONOMOUS-FIX-R3-20261201|1|bb87e5d06313416c5ee6ed1ec7674c615e50cb9c2e62ff34666856f689bb9467|1"
responds_to_request_id: "REQ-L1-CHANNEL-RECOVERY-AUTONOMOUS-FIX-R3-20261201"
responds_to_request_revision: "1"
package_sha256: "bb87e5d06313416c5ee6ed1ec7674c615e50cb9c2e62ff34666856f689bb9467"
skill_id: "l1-channel-recovery"
run_policy_ref: "POLICY-STATIC-V1"
knowledge_refs: []
consumer_profiles: ["code-analyzer", "code-fix", "issue-analyzer", "l1-github", "work-ledger-kernel", "doc-converter"]
reviewer_os: WINDOWS
review_scope: CODE_REVIEW
test_policy: "STATIC_ONLY"
execution_status: COMPLETED
limitations: ["static review by an automatically started Claude Code process; no package code was executed", "knowledge files were delivered as the REQUEST pinned them; which parts were actually read is reported by the reviewer in the text", "reviewer host is Windows; Linux, in-house LLM and MCP behaviour are not verified by this review"]
---

# 리뷰 결과

# R3 독립 정적 리뷰: Channel Recovery r0012 + r0011 보존 계약

- request_id: `REQ-L1-CHANNEL-RECOVERY-AUTONOMOUS-FIX-R3-20261201` / revision 1
- skill_id: `l1-channel-recovery`
- package_sha256(REQUEST 기재값): `bb87e5d06313416c5ee6ed1ec7674c615e50cb9c2e62ff34666856f689bb9467`

## 전체 판정

**최종 HANDOFF: `CHANGES_REQUIRED`** · BLOCKING 4 / MAJOR 7 / MINOR 4

- **타당한 방향:** Root Cause Fix와 Recovery 분리, 실행 모드와 쓰기 권한 분리, 제품 시험의 사용자 소유, RP1~RP5, RecoveryRule과 SearchRule 분리.
- **차단 이유:** r0012는 r0011 위에 덧씌운 변경 계약입니다. 남은 r0011 조항과 충돌하고, 새 단계의 전이·판정·예산이 닫혀 있지 않습니다. r0012 스스로도 단일 통합본 정합성 검토가 필요하다고 적었습니다(`r0012:5,117`).
- **진행 가능 범위:** 읽기 전용 G0(I0)는 가능합니다. seed 흐름을 포함한 I1 이후는 B1~B4 반영 전까지 보류를 권합니다.
- **판정 성격:** R2 결과는 가정하지 않았습니다. 모든 반례는 문서상 추론이며 실행한 것이 아닙니다.

`r0012:N`, `r0011:N`은 두 대상 MD의 줄 번호입니다.

---

## 1. BLOCKING

### NB1. 사용자 시험 전환 후에도 r0011의 쓰기 gate가 oracle·시험을 요구함
- **위치:** `r0011:44-45,60,172,175,196,241`; `r0012:5,43,94,112`
- **실패 조건:** r0011의 `SealedPlan`은 `frozen test_oracle_digest`를 갖습니다. 결정형 Gate 순서에는 `immutable oracle`이 있습니다. V1은 "LOCAL_FIX는 사전 oracle 강제", V5a는 "oracle·시험 argv를 계획 전 고정"입니다.
- **미갱신 범위:** r0012가 명시적으로 옮긴 것은 §4의 build·실행 부분(`:94`)과 일부 시험·§12 수락(`:112`)입니다. §3 gate, §5 V1, §10 V5a는 대체한다고 적지 않았습니다. `SeedPlan`에는 `user_test_plan_ref`만 있습니다.
- **반례:** 보존 조항을 따르면 oracle이 없어 모든 LOCAL_FIX가 HOLD이고, RP-T07·N01은 도달할 수 없습니다. 구현자가 임의로 gate를 빼면 B1의 강제 지점이 바뀝니다. r0011 §0·§10만 읽은 Qwen은 build·regression을 실행해 N09와 충돌합니다.
- **최소 수정:**
  - r0011 절·조항별 `유지 / 대체 / 삭제` 표를 만들고, 가능하면 단일 통합본으로 냅니다.
  - gate의 oracle 항목은 `frozen invariant + 정상 반례 + 정적 검사 목록 digest`로 명시 대체합니다. writer 범위 밖 읽기 전용으로 둡니다.
  - `SeedPlan`을 `SealedPlan`의 모든 gate 필드(`unit_key`, exact anchor, change_kind, diff 상한, risk/rollback, provider fingerprints)에 매핑합니다.
- **검증:** 시험 oracle이 없는 정상 양성 fixture가 `POLICY_AUTHORIZED`까지 도달해야 합니다. 대체 digest의 누락·변조는 쓰기 0이어야 합니다. 통합본에서 실행 build/test를 요구하는 문장이 0인지 대조합니다.

### NB2. 상태 전이가 닫혀 있지 않음
- **위치:** `r0012:46,63,66-88,134`; `r0011:77,104,130`
- **실패 조건·반례:**
  1. `SEED_ALREADY_PROTECTED`를 "추가 event"라고 선언했지만(`:134`) 전이표에 없고 방출 상태도 없습니다. `:88`의 미정의 event fail-closed에 걸려 FULL은 V3에 갈 수 없습니다.
  2. 판정 `PATCH_ONLY`(`:63`)가 `S_STATIC`·`V5d` event 목록(`:77,84`)에 없습니다. unit 하나의 정적 검토 미완료가 fail-closed F로 가면 독립 unit까지 중단됩니다.
  3. "정적 수정 반복 최대 1회"(`:63`)인데 모든 `S_STATIC`/`V5d` 결과는 report로만 갑니다. 반복 경로, 횟수 cursor, 재승인 gate가 없습니다.
  4. SearchRule은 "V3 진입 전 생성·반례 확인"(`:134`)이고 `:80`의 전이 조건입니다. 그런데 생성 상태·event·StageResult가 없고, gate는 "V3 첫 진입"(`:88`)에 적용한다고 합니다.
  5. "V2 관련 전이를 대체·보완, 나머지 유지"(`:66`)라 r0011의 `V2 VALID_RULE → V3`가 남는지 불명확합니다. 남으면 seed 단계를 우회합니다.
- **최소 수정:**
  - (state × event × mode × write_mode) 전체 표를 한 곳에 다시 씁니다.
  - SearchRule 상태(예: `V2S: READY/CONTRADICTED/HOLD/FAIL`)를 추가합니다.
  - `ALREADY_PROTECTED`, `PATCH_ONLY`, 반복(`REPAIR_ONCE`, 영속 counter)을 정의합니다.
  - 폐기하는 r0011 행을 명시하고, `S_*`의 `GLOBAL_STOP` 우선순위도 정합니다.
- **검증:** T04를 새 표 전수로 확장합니다. 모드 3 × 권한 2에서 각 event, 반복 2회 시도, 각 상태 직후 crash 재개를 포함합니다.

### NB3. SIMILAR_RECOVERY의 이미 해결된 PR/CL 경로가 정의되지 않음
- **위치:** `r0012:12,48,71,123,129-130,134`; N02(`:102`); `evidence/RECOVERY_r0008.md:14`
- **실패 조건:** SIMILAR도 `RECOVERY_RULE_READY`가 있어야 V3에 갑니다. RP3~RP5는 후보 복구점, 선행 부작용, 복귀 계약을 요구합니다. 어느 revision(before / after / current)에서 판정하는지 없습니다. `RecoveryRule`은 source pin이 하나입니다.
- **반례:** 병합된 수정 PR을 입력합니다. current에서 추적하면 위반이 없어 REQUIRED 지점이 없고 `NO_SAFE_POINT/HOLD`가 됩니다. "보호 충분" 처리는 ISSUE_FIX와 FULL만 정하고 SIMILAR는 빠졌습니다(`:134`). 핵심 용도가 V3에 도달하지 못하며, r0008의 "해결된 Seed만 보고 종결하지 않음"과 어긋납니다.
- **추가 모호점:** 로그·Jira가 없는 PR/CL이 RP1에서 `UNKNOWN`일 때, 탐색을 계속하는지와 후속 unit의 수정이 허용되는지 불명확합니다(`:123` 대 `:48`).
- **최소 수정:**
  - Rule을 `defect_pin`(before: 위반 성립)과 `current_pin`(보호 상태)으로 나눕니다.
  - SIMILAR의 `ALREADY_PROTECTED + before 위반 근거 + SearchRule READY → V3`를 추가합니다.
  - PR-only 입력의 최소 관찰 근거와 허용 수준(읽기 전용 / LOCAL_FIX 가능)을 표로 정합니다.
- **검증:** 해결된 PR(현재 Seed PROTECTED, 잔존 후보 1건)이 V3/V4에서 후보를 찾고 seed 수정 0이어야 합니다. before 근거가 없는 PR, 로그 없는 PR도 시험합니다.

### NB4. RecoveryRule gate가 기존 안전 조건을 잃었고 지점 선정이 판정 불가능함
- **위치:** `r0012:42,122-123,129-131,133`; `r0011:60-61,141`
- **실패 조건:**
  1. r0011의 Cause Rule gate는 **작성 맥락과 분리한 반례 검토**와 issue의 **동일 build 관찰 결속**을 요구했습니다. r0012는 이 gate를 대체한다고 하면서(`:122`) 새 gate에 둘 다 다시 쓰지 않았습니다. 분리 반례 검토(S5)는 코드를 쓴 뒤에만 있습니다.
  2. `RECOVERY_RULE_READY`의 결정형 조건이 없습니다. `unknowns[]`를 허용하는지, "안전에 영향을 주는 미조사"를 누가 정하는지 불명확합니다.
  3. 지점별 4분류를 하나의 seed 결과로 합치는 규칙이 없습니다. RP4의 `IMPOSSIBLE`이 "결함 불성립"인지 "그 지점에서 복구 불가"인지도 정의가 없습니다.
  4. "최소 변경 위치 우선"에 tie-break가 없습니다.
- **반례:** 다른 build의 로그와 그럴듯한 원문 경로로 Qwen이 C 지점을 READY로 냅니다. 정책 gate는 범위만 보므로 로컬 쓰기가 일어납니다. 또는 D가 PROTECTED, C가 REQUIRED일 때 실행마다 "이미 보호"와 "C 수정"이 갈립니다.
- **최소 수정:**
  - V2에 새 context 반례 호출을 명시하고 `REF_VERIFIED + MODEL_ASSESSED(non-contradicted)`를 요구합니다.
  - issue 경로의 `observation_build == target build` 결속을 `RecoveryRule` 필수 필드와 LOCAL_FIX 조건으로 복원합니다.
  - READY 조건: 필수 필드 충족, `detect_before_effect` 근거, 미분류 unknown 0(영향 불명은 영향 있음으로 처리).
  - 지점 enum과 seed 집계표, 결정형 정렬 키를 정의합니다.
- **검증:** 다른 build 로그, 작성자 PASS·반례 context CONTRADICTED, D 보호/C 필요, 동률 후보 2개(입력 순서 반전). 모두 쓰기 0 또는 동일 선택이어야 합니다.

---

## 2. MAJOR

### NM1. seed의 동일성·멱등 키가 없음 (M4)
- **위치:** `r0012:15,43`; `r0011:48`
- **반례:** `run_key`는 r0011의 `requested mode`를 쓰는데 r0012에서는 축이 둘(mode, write_mode)입니다. recovery mode를 키에서 빼면 FULL 요청이 ISSUE_FIX의 END 상태를 회수합니다. 넣으면 ISSUE_FIX 뒤의 FULL이 같은 seed를 다시 수정합니다. `candidate=SEED`는 literal이고, `candidate_key`의 `rule_key`가 어느 Rule인지 불명확합니다.
- **수정:** mode와 무관한 `seed_key = digest(Work, observation, base, build, selected anchor, object/generation)`를 둡니다. 기존 patch는 readback해 재사용하거나 HOLD합니다. `run_key`에는 두 축을 모두 넣습니다.
- **검증:** ISSUE_FIX→FULL, ANALYZE→LOCAL_FIX, 동시 실행에서 seed writer 호출이 최대 1회여야 합니다.

### NM2. seed 수정이 전체 선판정보다 앞서고, 통합에는 상태와 writer가 없음 (M3)
- **위치:** `r0012:47,51,86,111`; `r0011:169`
- **반례:** seed가 wrapper W를 고칩니다. V3/V4는 clean base를 보므로 W에 의존하는 후보를 REQUIRED로 내고 unit이 W를 다르게 고칩니다. seed는 §9 그래프의 vertex가 아니어서 중복 발견이 결정형이 아닙니다. 통합 branch는 "별도 gate"뿐입니다. merge나 cherry-pick을 누가 하는지 없어 Code Fix 단일 writer 원칙의 예외가 생길 수 있습니다.
- **수정:** seed를 frozen vertex로 그래프에 넣고 같은 edge 규칙을 적용해, 연결된 unit은 HOLD합니다. 대안으로 FULL은 seed 계획까지만 만들고 V4 뒤에 함께 unit을 구성합니다. V0 범위에서는 통합 자동화를 제외하고 "독립 patch + 적용 순서 제안"만 남기기를 권합니다. 유지하려면 상태, writer, 승인, 전수 재검증을 정의합니다.
- **검증:** N11을 위 wrapper 사례로 구체화하고, 미승인 합성 commit 0을 확인합니다.

### NM3. 새 단계의 모델 계약·예산·탐색 상한이 없음 (M8)
- **위치:** `r0012:56-61,88,126-131`; `r0011:134-146`
- **실패 조건:** r0011 호출표에는 RP1~RP5, SearchRule, S2~S5가 없고 V2a/V2b/V5d는 Cause Rule·build 기반입니다. r0011은 "상한 불명이면 모델 단계 HOLD"이므로 새 단계가 모두 HOLD가 될 수 있습니다. `visited(node,field,context,target,generation)`는 context·generation이 늘면 종료를 보장하지 못합니다. 예산 소진 시 event도 없습니다. `:88`의 "§7"은 r0012의 §7(사용자 시험)이 아니라 r0011의 §7로 보입니다.
- **수정:** 단계별 질문, 입력·출력 상한, enum, context, retry를 새 표로 씁니다. 추적 깊이, node·edge 수, context 병합 상한을 승인 예산 항목으로 두고, 소진은 `PARTIAL → HOLD`로 정합니다. seed 몫과 unit 몫의 사전 배분도 정합니다.
- **검증:** 재귀·순환 IPC, generation 증가 fixture의 유한 종료, seed가 예산을 소진한 FULL의 장부.

### NM4. 정적 검토의 통과 기준과 입력이 객관화되지 않음 (B3)
- **위치:** `r0012:54-63,94`; `r0011:51,55,176-181`
- **실패 조건:**
  - S별 성공 enum이 없고, "중대한 미확인"과 "합의된 coverage"가 미정입니다. 무엇이 중대한지 모델이 정하면 자기 통과가 됩니다.
  - `PATCH_ONLY`가 r0011에서는 승인 범위·원본 보존 확인을 포함했는데, r0012 정의는 "diff 확인, 검토 미완료"뿐입니다.
  - r0011의 입력 식별은 compile flags와 generated input hash를 요구합니다. 빌드를 하지 않는 clean worktree에서 이를 얻는 방법이 없습니다.
- **수정:**
  - `check_id`별 필수 여부, 결과 enum, coverage 분모를 고정하고 controller가 집계합니다. 필수 항목의 UNKNOWN은 모두 `STATIC_UNKNOWN`입니다.
  - `PATCH_ONLY`는 S1 PASS를 전제로 합니다.
  - compile DB와 생성물은 사용자가 제공한 pin 고정 입력만 쓰고, 없으면 해당 분석을 UNKNOWN으로 둡니다.
- **검증:** 필수 check 하나만 UNKNOWN, S1 FAIL인 diff, generated header 부재에서 PASS 승격 0.

### NM5. 사용자 시험 증빙의 결속 조건이 약함 (B2)
- **위치:** `r0012:92-94,110`; `r0011:55-56`
- **반례:** 사용자가 원본 checkout을 빌드해 PASS를 제출합니다. tree digest를 가이드에서 베껴 적으면 문자열은 일치합니다. 수정 파일이 실제로 컴파일됐는지의 확인과 음성 대조가 가이드 필수 항목에서 빠졌습니다. 사용자가 canonical tree digest를 계산하는 방법도 없습니다.
- **수정:** 증빙 최소 필드를 정합니다(실행자, 시각, source 경로, 수정 파일 hash, compiled TU 경로·hash, target/config, 시험 범위, 로그 참조). digest 확인 수단은 지원되는 것만 안내합니다. 상태는 `USER_REPORTED / MATCHED / UNMATCHED`로 두고, MATCHED도 Recovery의 제품 검증으로 표시하지 않습니다. 음성 대조는 사용자 수락 절차의 권장 항목으로 남깁니다.
- **검증:** N10에 원본 경로 빌드, TU 증빙 누락, digest만 복사한 증빙을 추가해 MATCHED 0.

### NM6. 수락시험이 충돌하거나 헐거움 (B4, AR08·AR09)
- **위치:** `r0012:98,105-107,112,161`; `r0011:196,237-241`
- **실패 조건·반례:**
  - N07은 "실제 diff 없이 항상 HOLD/PASS"만 겨냥합니다. diff를 만드는 항상 PASS 검토기는 N05를 통과합니다. N06은 `FAIL/UNKNOWN`을 모두 허용해, N05 모양만 PASS하고 나머지는 UNKNOWN인 검토기를 구별하지 못합니다.
  - §12의 표본 분포·정확도 하한이 세 모드와 정적 판정에 다시 매핑되지 않았습니다.
  - I5 gate의 T12·T15가 사용자 수행으로 옮겨져, I6의 사용자 E2E 전에는 I5가 닫히지 않습니다.
  - I1에 seed 흐름을 넣는데(`:98`), 정책 gate(I3)와 격리(I4)보다 앞섭니다.
  - T22(추가 프롬프트 0, V6b)는 빌드 없이 검증할 수 있는데 사용자 E2E 이동 대상에 묶였습니다.
- **수정:**
  - 의미 반례를 심은 fixture는 근거를 붙인 `STATIC_FAIL`을 요구합니다.
  - 모드별 `REQUIRED/PROTECTED/IMPOSSIBLE/UNKNOWN/NO_SAFE_POINT` 정답과 하한을 둡니다.
  - N·RP-T·T를 I0~I6에 다시 배치하고, T는 `자동 정적 / 사용자`로 나눕니다.
  - I1의 seed는 계획까지(writer stub)로 한정합니다.
- **검증:** 항상 PASS·HOLD·UNKNOWN stub이 각각 FAIL. 각 차수 gate가 선행 차수 산출물만으로 판정 가능한지 대조.

### NM7. 책임 변경과 변경 파급이 갱신되지 않음 (M1, AR01·02·05·10)
- **위치:** `r0012:11,118`; `r0011:17`; HTML 00절·01절·02절
- **문제:** ISSUE_FIX는 "최초 이슈 분석 및 수정"을 Recovery의 종료 가능한 모드로 만듭니다. HTML 그림은 "이슈 분석/수정"을 Fix Workflow에 둡니다. r0011의 아키텍처 개정 제안은 seed 모드, 사용자 시험 소유, 시험 후 보고 갱신을 다루지 않습니다. r0012에는 영향 컴포넌트 표가 없습니다.
- **수정:** 같은 이슈를 Fix Workflow와 Recovery가 중복 처리하지 않는 소유 규칙(Work 연속성, 호출 방향)을 씁니다. 아키텍처 개정 제안과 영향 표를 갱신합니다. 정본 변경은 별도 승인입니다.
- **검증:** AR 대조표. 같은 Work에 Workflow 수정이 진행 중일 때 ISSUE_FIX writer 0.

---

## 3. MINOR (비차단)

| ID | 위치·실패 조건 | 제안 | 검증 |
|---|---|---|---|
| n1 | `r0012:4`의 아키텍처 링크가 가변 `main`. 본문에 리뷰·R2 지시(`:5,113,117-118`). 기준 r0011 링크 commit(`dce2fc47…`)이 manifest의 commit(`b0777cca…`)과 다름(blob은 동일 기재) | commit 고정, 인계 본문에서 리뷰 문구 분리, 차이 사유 기록 | T29 |
| n2 | `r0012:15`의 "동일 원인 결함 탐색"이 Root Cause 분리와 어긋남. `r0011:172`의 V5a 선택지 "원인 수정"이 남음 | "동일 보호 결손 탐색"으로 바꾸고 원인 수정 선택지 삭제 | upstream 원인 수정 계획이 gate에서 거절되는지 확인 |
| n3 | `r0012:140-143`의 한계 서술 보강 필요. 제 배경지식상 Clang Static Analyzer의 함수 간 분석은 주로 번역 단위 안이고 cross-TU는 제한적(이번에 대조 안 함). sender/receiver IPC에 바로 옮길 수 없음. 모델 판단은 Polyspace식 "안전" 보증이 아님 | TU 한계와 "모델의 PROTECTED는 증명 아님"을 명기. NASA 자료는 개념 참고로 표시. URL 확인 주체·범위 기록 | G0에서 URL과 provider 능력 대조 |
| n4 | `r0012:97,109`: build/test 금지의 강제 지점이 불명. Code Fix나 Analyzer의 하위 호출, Git hook이 빌드할 수 있음 | gate와 G0에 `no_build_test` 능력 추가, 미실증 provider는 호출 금지 | 하위 build 호출·hook 주입 시 차단 |

---

## 4. R1 18건 closure (r0011 + r0012 통합 기준)

`CLOSED`는 설계 문서상 폐쇄이며 구현 확인이 아닙니다. `G0_PENDING`은 설계는 있고 실제 지원 확인이 남았다는 뜻입니다.

| R1 | 판정 | 근거·잔여 | 수락시험 |
|---|---|---|---|
| B1 | DESIGN_GAP | 외부 정책·자체 승인 금지는 유지. oracle·SeedPlan 충돌(NB1) | T08~T10, NB1 |
| B2 | DESIGN_GAP | digest 유지. 빌드 없는 입력과 사용자 결속(NM4, NM5) | T11, T13, N10 |
| B3 | DESIGN_GAP | 사실/모델 구분 유지. 규칙 반례 gate·집계(NB4, NM4) | N05, N06 |
| B4 | DESIGN_GAP | 양성 fixture 있음. 하한·stub·차수(NM6) | N07, T20, T21 |
| M1 | DESIGN_GAP | 신규 모드의 책임 파급(NM7) | T23 |
| M2 | DESIGN_GAP | 전이 미폐쇄(NB2) | T04 |
| M3 | DESIGN_GAP | unit은 유지. seed가 선판정을 앞섬(NM2) | T16, T17, N11 |
| M4 | DESIGN_GAP | seed 키(NM1) | T18, T19 |
| M5 | G0_PENDING | `r0011:47,173-174` 유지. hook·sandbox 실증 필요 | T09 |
| M6 | DESIGN_GAP | timeout 제외는 유지. 동일 build gate 승계 불명(NB3, NB4) | T05, RP-T05 |
| M7 | G0_PENDING | analysis-only·local-only 실증 필요(n4) | T07, T10 |
| M8 | DESIGN_GAP | DENIED는 유지. 새 단계 예산(NM3) | T24 |
| M9 | G0_PENDING | Map 활성 기준 유지, 실측 없음 | T26, T27 |
| m1 | DESIGN_GAP | 새 enum과 N·RP-T의 차수 대응 없음(NB2, NM6) | T23 |
| m2 | G0_PENDING | writer kind/size·Viewer·cleanup | T28 |
| m3 | CLOSED | 이중 저장 실패 시 신규 쓰기 0(`r0011:114,189`) | T18, T28 |
| m4 | DESIGN_GAP | n1 | T29 |
| m5 | G0_PENDING | S4의 단순 문자열 PASS 금지 유지. 도구·Jira 조회 확인 필요 | T05, T30 |

**합계:** CLOSED 1 · G0_PENDING 5 · DESIGN_GAP 12

---

## 5. REVIEW_SCOPE 8항목과 AR01~AR10

| 항목 | 판정 | 지적 |
|---|---|---|
| 1 모드·권한·Recovery 경계 | 축 분리는 적절, 보완 필요 | NB3, NM1, n2 |
| 2 RP1~RP5·IPC·Map | 확인 항목은 대체로 포함. 판정·종료 미폐쇄. DENIED 우회 금지 유지 | NB4, NM3. 공유 RF·타 Stack은 S4에 있으나 RecoveryRule 필드에 없으므로 NB4 수정 때 추가 권장 |
| 3 Rule 분리·전이·재개·통합 | 차단 | NB2, NB3, NM1, NM2 |
| 4 승인·writer·V5d | 보완 필요 | NB1, NM4 |
| 5 사용자 시험 경계 | 원칙 적합, 결속과 강제 보완 | NB1, NM5, n4 |
| 6 외부 방법론 | 도구 도입을 전제하지 않음은 적합. 출처는 제가 검증하지 못함 | n3 |
| 7 시험·수락 | 충돌 있음 | NM6 |
| 8 AR·G0·저장·회귀 | G0 미확인 구분은 유지 | NM7 |

검증 주체는 모두 이 리뷰어(Claude Code, Windows, 정적 읽기)입니다.

| AR | 판정 | 지적 | HTML에서 읽은 절 / 상태 |
|---|---|---|---|
| AR01 운영 구조 | 개발·운영 분리는 r0011에 유지, 파급 보완 | NM7 | 00 / READ |
| AR02 책임 경계 | 보완 필요 | NM2, NM7 | 01, 02 / READ |
| AR03 기존 기능 재사용 | 원칙 적합 | n4 | 02 / READ |
| AR04 데이터 소유권 | Writer 재사용 적합, seed 키·증빙 상태 보완 | NM1, NM5 | 03 / READ |
| AR05 Manual/Automation | 구분 유지 | NM7 | 00 / READ |
| AR06 실제 인터페이스 | G0_PENDING | n4 | 00, 01A / READ |
| AR07 접근 권한 | DENIED·무원격 유지, gate 충돌 | NB1, n4 | 00, 03 / READ |
| AR08 회귀 | 시험 재배치 필요 | NM6 | 04 / READ |
| AR09 완료 판정 | 미충족 | NB1, NM4, NM6 | 03, 04 / READ |
| AR10 변경 파급 | 미기재 | NB1, NM7 | 06 / READ |

---

## 읽은 knowledge 파일

REQUEST에 pin된 knowledge는 **없습니다**.

- **전체를 읽음:** `__SKILL_COLLAB_CONTEXT__/FILE_INDEX.txt`, r0012, r0011, `REVIEW_SCOPE.md`, `SOURCE_MANIFEST.json`, `evidence/R1_REVIEW_RESULT.md`, `evidence/R1_GPT_DISPOSITION.md`, `evidence/INTERNAL_CHECK.md`, `evidence/CoWork_L1_Integrated_Architecture_20261125_KST.html`(00~06절 텍스트, 렌더링 안 함), `evidence/SKILL_CAPABILITY_CATALOG.md`
- **검색으로 일부만 읽음:** `evidence/RECOVERY_r0008.md`
- **읽지 않음:** `evidence/RECOVERY_r0010.md`, `evidence/SOURCE_MAP_r0005.md`, `evidence/UPDATER_EXECUTION_r0005.md`. Source Map·Updater 수치는 r0011과 R1 기록의 인용에만 의존했습니다.

**원본/ZIP 대조:** `SOURCE_MANIFEST.json`의 11개 항목은 기재 bytes가 `FILE_INDEX.txt` 크기와 모두 일치합니다. r0012와 HTML의 manifest 값은 제가 대조한 commit·blob·SHA-256·bytes에서 REQUEST 기재값과 같습니다(HTML revision r0004 포함). hash와 원격 원본은 계산·조회하지 않았습니다.

## 판단 기준 consumer profile

문서 설명만으로 판단했고 실제 지원은 확인하지 않았습니다.

| profile | 설계가 필요로 하는 것 | 상태 |
|---|---|---|
| code-analyzer | def/use·message mapping·guard·state 근거, 빌드 없는 분석 | 미확인 (NM3, NM4) |
| code-fix | 정책 승인 소비, local-only, no-shelve, build/test 미실행 | 카탈로그는 shelve 포함. 미확인 (NB1, n4) |
| issue-analyzer | analysis-only, 관측점·build 식별 출력 | 미확인 (NB4) |
| l1-github | 격리 worktree, hook 통제, journal | 미확인. 통합 branch 역할 미정 (NM2) |
| work-ledger-kernel | seed·unit 상태, 사용자 증빙, readback | 수용 필드 미확인 (NM1, NM5) |
| doc-converter | 검증 IR 변환 | 책임 분리 적합. 호출 미확인 |

## 미검증 항목

- 활성 `l1-channel-recovery`와 provider의 실제 action·권한·버전, `skillsilent`, 정책·락·sandbox
- 코드 구현, 빌드, N01~11·RP-T01~08·T01~30 실행, 제품 효과
- Linux, 사내 LLM(Qwen), MCP, Cron, Job-list
- `r0012:145-149`의 외부 URL과 "2026-12-01 확인" 주장(네트워크 조회 안 함)
- R2의 승인·READY·결과·영수증
- `INTERNAL_CHECK.md`의 24/24 PASS는 r0011에 대한 문서 주장이며 제 실행 결과가 아닙니다. r0012의 자체 점검 결과는 읽은 파일에서 확인하지 못했습니다(`r0012:116`은 점검 대상만 나열).

## 공통 knowledge 정정 제안 (반영 여부는 GPT가 결정)

1. **카탈로그:** code-fix, issue-analyzer, code-analyzer의 "build/test 미실행 모드" 지원을 `UNKNOWN(G0)`으로 표시합니다.
2. **통합 아키텍처:** Recovery의 3개 모드, seed 수정과 Fix Workflow의 경계, 제품 시험의 사용자 소유를 개정 후보로 둡니다. 00절의 "분석·구현·시험" 흐름에 이 예외를 구분합니다.
3. **공통 설계 규칙 후보:** (a) 변경 계약(delta) 인계는 조항별 `유지/대체/삭제` 표가 있어야 최종 인계가 가능합니다. (b) 본문에서 선언한 event·판정은 전이표와 기계적으로 대조합니다. (c) 실행 시험을 사용자에게 옮기면 gate, 판정 수준, 개발 차수의 시험 의존도 함께 갱신합니다.
