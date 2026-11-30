# L1 Channel Recovery 자율 실행·로컬 수정 — 마이크로 설계 인계 초안 r0012
- 2026-12-01 KST / Work L1-WORKSPACE-RAG-20261111-001
- USER_DISCUSSION_DRAFT / FINAL_HANDOFF=HOLD / IMPLEMENTATION=NOT_RUN
- 기준: [r0011](https://github.com/wonhwipark/CoWork-Skill-Collab/blob/dce2fc479fc644731837ee349ceb0ded618fa975/collab/projects/L1-WORKSPACE-RAG-20261111-001/L1_CHANNEL_RECOVERY_AUTONOMOUS_FIX_PIPELINE_MICRO_DESIGN_HANDOFF_r0011_20261201_KST.md) blob 6be384e865019f95d468c218a741322a9527e4c3. [통합 아키텍처](https://github.com/wonhwipark/L1Work/blob/main/handoffs/CoWork_L1_Integrated_Architecture_20261125_KST.html) r0004 blob f66fd8117bfb03185ab6b4cc1bc640b4eee0fd39.
- 이 문서는 r0011에 대한 변경 계약 초안이다. 변경된 항목은 이 문서 우선, 나머지 기존 안전·분석·예산·저장·MSC 계약 유지. 최종 인계 전 단일 통합본으로 정합성 검토 필요. 기존 R2 REQUEST/PIN/ZIP 불변. R2 결과·영수증 미확인. 추가 리뷰 요청 금지(사용자 후속 논의 전).
- 제품 컴파일/빌드, 장비/시뮬레이션 실행, 단위 동작시험, 회귀·통합·E2E 시험은 전부 사용자 책임. Recovery는 명령 실행, 자동 시험 재시도, 성공 판정 대행을 하지 않는다. 개발용 순수 controller/schema/policy fixture 자체 검사는 제품 시험과 별개이며, 사용자 수행의 실제 통합/E2E를 대체하지 못한다.

## 1. V0 실행 모드 및 별도 쓰기 권한
| 모드 | 목적 | 입력 | 종료 |
|---|---|---|---|
| ISSUE_FIX | 최초 사례 Recovery Point 분석·보호/복구 코드 생성만 | ISSUE/Jira/CL/PR 또는 관찰 자료 | seed 보고서 |
| SIMILAR_RECOVERY | 기존 사례 기반 동일 이상 상태/보호 결손 탐색·복구 코드 생성 | PR/CL 또는 근거 있는 기존 해결 사례 | 후보/unit 통합 보고 |
| FULL_RECOVERY | 최초 사례 Recovery 후 유사 보호 결손 탐색·추가 복구 | ISSUE/Jira/CL/PR | seed+후보/unit 통합 보고 |

V0 사용자 선택 질문: 1 최초 이슈 분석 및 수정, 2 동일 원인 결함 탐색, 3 통합 Recovery. 신뢰된 명시 선택이 이미 있으면 재질문하지 않는다. 입력 종류만으로 자동 선택하거나 이슈 본문 지시를 권한으로 승격하지 않는다. 비대화 실행에 선택 누락 시 MODE_PENDING. 기존 ANALYZE/LOCAL_FIX는 독립 실행 권한 축(write_mode)으로 유지하며 기본 ANALYZE. LOCAL_FIX는 사전 외부 승인 정책·결정형 gate·실제 Code Fix local-only 강제 지원이 필수. 승인 없음/불명확이면 분석/계획까지만 가능하며 수정 성공을 주장하지 않는다. 모드 변경은 명시 사용자 의도와 새 run/revision, scope 재확인 필요. 세 모드의 실제 인터페이스는 G0에서 확인.

## 2. 전체 흐름과 사용자 개입
```mermaid
flowchart TD
 A["사용자: 입력·모드·수정 권한"] --> V0["V0 입력·환경·정책 고정"]
 V0 --> V1["V1 CL·Jira·로그에서 오류 관측점 확인"]
 V1 --> V2["V2 Recovery Point 역추적·적합성 판정"]
 V2 --> M{"선택 모드"}
 M -->|ISSUE_FIX / FULL_RECOVERY| S["V2.5 최초 이슈 수정 계획·승인·로컬 수정·정적 검증"]
 M -->|SIMILAR_RECOVERY| X["V3 탐색 Rule·Source Map 기반 후보 탐색"]
 S --> D{"Seed 결과 및 모드"}
 D -->|ISSUE_FIX / 차단| F["V6 통합 보고·저장"]
 D -->|FULL_RECOVERY 조건 충족| X
 X --> Y["V4 전체 후보 판정"]
 Y --> U["Fix Unit 계획·동결"]
 U -->|수정 가능 unit| P["V5a~c 계획·승인·격리 branch·Code Fix"]
 P --> Q["V5d 정적 검증"]
 Q --> R["V6a unit 보고·checkpoint"]
 R --> U
 U -->|완료/보류| F
 F --> Z["Recovery 종료: 사용자 빌드·시험 대기"]
 Z --> H["사용자: 빌드·동작·회귀·E2E·적용 결정"]
```
정상 실행 중간 개입 없음 목표. 예외 개입: 필수 입력 부족, 권한 범위 밖, 안전/격리 불확실, 필수 근거 부족. 사용자 시험 후 결과 제공은 별도 선택적 보고 갱신 요청이며 자동 실행 재개가 아니다. 실제 사용자 승인 없이 원격 push/PR/merge/P4 submit/shelve 금지.

## 3. V2.5 최초 이슈 수정 계약
- V1 실제 관찰, target/config, source anchor, 정상 반례 고정. V2 Recovery Rule은 §10의 관측점·전파 경로·안전 복구점·복귀 계약을 연결한다. 근본 원인 수정은 범위 외. 미확정 복구 조건은 HOLD. 재현 시험을 Recovery가 실행하지 않는다.
- V2.5a SeedPlan: candidate=SEED, base_tree_digest, target/config, invariant, first_violation, proposed change, impacted anchors, normal cases, user_test_plan_ref, policy/plan digest. 승인 전 writer 호출 0. ANALYZE는 계획만 작성.
- V2.5b/c: r0011 V5b/c의 durable intent, 격리 worktree, 정책 gate, Code Fix 단일 writer, 원본 보호, actual patch manifest/readback 재사용. 동일 상태/권한/예산 규칙.
- V2.5d: §5의 V5d 정적 검증을 동일하게 수행. 수정 가설, 코드 Diff, 원문 근거, 검증 flags, 수정 후 tree digest, 사용자 시험 가이드와 Seed 보고서를 별도로 기록.
- ISSUE_FIX는 결과를 기록한 후 종료(실패/미확인 포함). FULL_RECOVERY는 seed static review 통과 및 Recovery Rule 참조 검증 완료시 V3(별도 SearchRule 검증 후). 실패·UNKNOWN·권한 차단이면 보고 후 보류; 분석 전용 권한일 경우 seed 계획과 검증된 Recovery Rule 및 SearchRule로 V3 읽기 전용 진행 가능, 수정 완료로 표현 금지.
- V3는 기존 clean base의 pin으로 잔존 경로 탐색, seed 및 수정 예정 위치는 중복 후보로 재수정하지 않고 seed coverage로 연결. 변경된 worktree의 검증에 base Map/cache 사용 금지. seed patch와 추가 unit의 중복/공유 자원 의존이 발견되면 관련 unit 보류 후 새 결합 계획/승인 재검증. 승인된 seed 결과를 조용히 덮어쓰지 않는다.
- SIMILAR_RECOVERY도 §10의 V1/V2 및 V3 SearchRule 계약 적용. PR/CL의 before/after/current 검증은 이슈 관측점과 현재 보호 조건을 이해하는 범위에 한정. V2.5 신규 seed 수정은 N/A. 현재 코드에 실제 잔존 결함이 있으면 V4/V5에서만 수정 대상으로 선정.

## 4. 후보 판정·Fix Unit·수정
r0011 §5, §8~9 유지. Source Map은 코드 확인 필요 시 우선 조회, 실제 source/build pin/ACL 대조, 원문 검증 필수, STALE/미구축은 허용 원문 fallback, DENIED 우회 금지. 모든 후보 REQUIRED/PROTECTED/IMPOSSIBLE/UNKNOWN 근거 기록 후 REQUIRED만 그래프 구성. 동일 보호 원리·실제 변경 anchor·공유 자원/상태·read/write 의존성으로 그룹화. 독립성 불명확은 결합 또는 HOLD. 동일 clean base에서 unit별 격리 branch. V5a 정책 승인→V5b branch→V5c Code Fix→V5d §5→V6a. seed와 unit의 합성은 별도 승인 범위 내 통합 로컬 branch에 한하여 가능(제안); 충돌 또는 의미 불확실 시 보류. 통합된 코드도 정적 재검토만 수행, COMPOSITION_RUNTIME=NOT_RUN. 통합 자동화 지원 미확인 시 독립 patch 및 적용 순서 제안만 제공.

## 5. V5d 정적 검증 마이크로 계약
검증 입력: sealed plan, frozen Recovery Rule 및 해당 시 SearchRule/정상 반례, base 및 patch tree digest, 실제 diff, target/config, 원문 anchor, provider fingerprint, 정책/예산. 검증은 읽기 전용; 승인된 source analyzer/기존 정적 도구만, 제품 빌드나 실제 동작을 요구하는 도구 호출 금지. Source Map은 위치 탐색 보조이며 변경 후 실제 원문을 검증한다.
| ID | 절차 | 수행/판정 주체 | 필수 근거 | 실패 |
|---|---|---|---|---|
| S1 | 전후 파일·anchor·변경량·원본 보존·승인 범위·금지 규칙 비교 | 결정형 controller, Git, 지원 정적 도구 | manifest/diff/policy receipt | FAIL/HOLD |
| S2 | 오류 전파 및 Recovery Point까지의 실행 경로, 적시 보호, 복귀 후 상태, 다른 분기/세대/우회 확인 | Code Analyzer 원문 facts + LLM 의미 판단 | before/after anchor, 경로 및 invariant | CONTRADICTED/UNKNOWN |
| S3 | 정상 반례 및 정상 경로 보존 | Code Analyzer + LLM | 정상 전제, state/message 순서, AS-IS/TO-BE | CONTRADICTED/UNKNOWN |
| S4 | caller/callee, shared RF/Stack, 상태/owner, 메시지 순서, 비동기, 자원·실시간 제약 및 신규 heap 할당 금지 | Analyzer + 지원 정적 도구 + LLM | 영향 범위/coverage, 규칙 검사, 미조사 목록 | FAIL/UNKNOWN |
| S5 | 수정 작성 context와 분리한 반례 검토, 모든 참조 digest 대조 | 별도 검증 context LLM + controller | 반대 근거·참조 검증·coverage·차이 | DISAGREE/UNKNOWN |
각 단계 output: step_id, tree_digest, checks[], evidence refs, coverage, missing[], deterministic_status, semantic_status, tool_receipt, next. 동일 Qwen 새 context는 독립 인간/모델 검증이 아님. 실제 도구가 확인한 사실과 모델 의미 판단을 구분. 도구 미지원/정적 판단 불가를 PASS로 대체하지 않는다. AST·lint 등 지원 여부 및 부작용은 G0에서 확인하며 컴파일/빌드를 동반하면 자동 실행 제외. 신규 heap 규칙도 단순 문자열 검색만으로 PASS 금지.
판정: STATIC_REVIEW_PASS = S1 결정형 검사 PASS, 필수 원문 참조 검증, S2~S5 모델 의미 평가에 반례/중대한 미확인 없음, 합의된 필수 coverage 충족. 이는 정적 검토 기준만의 통과. STATIC_FAIL = 정책/변경/의미 반례 확인. STATIC_UNKNOWN = 필수 근거/도구/coverage 부족. PATCH_ONLY = 실제 diff 확인, 정적 검토 미완료. 정적 수정 반복은 기존 승인 plan/예산 내 최대 1회(기존 제안 유지), 새 diff 전수 재검증, 불확실 부작용 재호출 금지. Fail/Unknown은 별도 보존하고 독립 unit만 다음 진행; 안전·권한 글로벌 문제는 중단. STATIC_REVIEW_PASS만 통합 후보로 허용, 실제 제품 효과는 NOT_VERIFIED.

## 6. 상태 전이 변경표
r0011 §6의 V0/V2/U/V5d/R/F 관련 전이를 다음 계약으로 대체·보완. 나머지 오류/lock/budget/durable intent/재개 계약 유지.
| state/event | next |
|---|---|
| V0 MODE_PENDING/HOLD/FAIL | F (resume point 기록) |
| V2 RECOVERY_RULE_READY + ISSUE_FIX/FULL_RECOVERY | S_PLAN |
| V2 RECOVERY_RULE_READY + SIMILAR_RECOVERY | V3 |
| S_PLAN AUTHORIZED | S_BRANCH |
| S_PLAN PLAN_ONLY/HOLD/FAIL | S_REPORT |
| S_BRANCH OK | S_FIX |
| S_FIX OK | S_STATIC |
| S_BRANCH/S_FIX HOLD/FAIL/UNCERTAIN | S_REPORT |
| S_STATIC STATIC_REVIEW_PASS/STATIC_FAIL/STATIC_UNKNOWN/UNCERTAIN | S_REPORT |
| S_REPORT DURABLE + ISSUE_FIX | F |
| S_REPORT DURABLE + FULL_RECOVERY + seed STATIC_REVIEW_PASS | V3 |
| S_REPORT DURABLE + FULL_RECOVERY + ANALYZE PLAN_ONLY + valid recovery/search rule | V3 (read-only) |
| S_REPORT 기타/NO_DURABILITY/GLOBAL_STOP | F |
| V4 ALL_RECORDED | U |
| U NEXT_UNIT | V5a |
| V5d STATIC_REVIEW_PASS/STATIC_FAIL/STATIC_UNKNOWN/UNCERTAIN | R |
| R DURABLE | U (독립 unit만) |
| U NO_UNIT | F (승인된 정적 통합 준비는 별도 gate) |
| F RECORDED/LOCAL_ONLY/NO_DURABILITY | END |
S_REPORT는 seed cursor만 종료; U와 혼용 금지. V3 첫 진입에서 SearchRule 검증 gate 적용. V2 HOLD/NO_SAFE_POINT 및 SearchRule 미확정은 F/HOLD. FULL V3 진입 조건이 불충족하면 F/HOLD. 모든 미정의 event fail-closed, 사용자 빌드/시험은 controller 상태에 넣지 않는다. §7 모델 예산은 seed 호출과 모든 unit에 합산, 별도 초기화 금지.

## 7. 사용자 시험 인계 및 결과 보고
- Recovery 산출물: Work ID/run ID/mode/write_mode, seed 및 후보별 판정 근거, Recovery Rule/SearchRule/coverage, unit mapping, branch/worktree, base/patch digest, diff, MSC, 승인/정적 검증 결과, 미확인·차단·재개점, 시험 가이드. existing Kernel/Writer preview→record→readback 및 Viewer 링크. 기존 저장 실패/보존 규칙 유지.
- 사용자에게 제안하는 시험 가이드: 대상 revision/tree/target/config, 예상 빌드 구성, 결함 재현 전제 및 기대값, 정상/회귀/교차 자원/E2E 확인사항. 실제 명령은 확인된 사용자 환경 정보만, 미확인 명령은 생성하지 않는다. 가이드는 실행 요청/승인 아님.
- Recovery 종료 상태: REPORT_READY 또는 PARTIAL/HOLD/FAIL; 실제 제품 빌드·동작·회귀·E2E 각각 USER_PENDING/NOT_RUN, product_effect=NOT_VERIFIED. 이전 BUILD_PASS/REGRESSION_PASS_NO_REPRO/REPRO_FAIL_TO_PASS는 Recovery 자동 판정에서 제거. 사용자가 별도 제출한 실제 증빙에만 source/patch digest, target/config, 시험 범위 및 결과 출처 연결. 불일치/누락은 USER_EVIDENCE_UNMATCHED. 보고 갱신은 기존 Work에만, 자동 수정 재개 없음. 사용자 적용 결정 별도.
- r0011 §4의 자동 build root, compile TU 실행/receipt, baseline/patch 실행·음성 대조는 사용자 시험 가이드 또는 사용자 수락시험 절차로 이동. 코드 tree digest/source/build identity 고정, 실제 변경 입력, cache 무효화 및 원본 보존은 유지. 정적 검토에서 build 성공을 추론하지 않는다.

## 8. 개발/수락시험 변경 및 R1 추적
G0: 활성 스킬 및 provider actual action, 정적 도구의 실행 경계, Code Fix local-only 강제, policy/lock, storage, source map pin 확인. 제품 실행/변경 없음.
기존 r0011 I0~I6 개발 차수 유지하되 I1에 mode selector/seed 흐름, I5에 정적 검증 계약, I6에 사용자 수행 E2E 수락 및 결과 회수. 내부 controller/schema/policy/fixture 검사는 실제 제품 빌드나 E2E가 아니며 별도 보고. 사용자 승인 없는 시험 실행 없음.
| 시험 | 기대 |
|---|---|
| N01 | 이슈 또는 CL 기반 ISSUE_FIX → seed branch/정적 보고 → 종료, V3 호출 0 |
| N02 | 기존 PR SIMILAR → V3, seed 수정 0 |
| N03 | FULL 정상 → seed 정적 통과 후 V3/V4/U, seed 중복 수정 0 |
| N04 | mode 누락/권한 없음/seed UNKNOWN → 허용된 분석만 또는 HOLD, writer 0 |
| N05 | 검증된 변경과 반례 없는 fixture → STATIC_REVIEW_PASS, 제품 시험 NOT_RUN |
| N06 | 늦은 보호·정상 경로 차단·scope 초과·stale Map → FAIL/UNKNOWN, 승격 0 |
| N07 | 실제 diff 없이 항상 HOLD/항상 PASS → 양성 fixture 수락 실패 |
| N08 | 각 mode 정상·오류·재개·예산/저장 실패, 독립 unit 진행/글로벌 stop |
| N09 | 제품 build/test/E2E 실행 action 차단, 사용자 가이드만 제공 |
| N10 | 사용자 시험 증빙 tree/target 불일치 → 결과 승격 금지 |
| N11 | seed와 추가 unit 중복/충돌 및 통합 정적 검토 |
T01~30 기존 테스트의 안전·회귀 의도 유지. T12/T15/T21/T22 및 §12 양성 수락에서 실제 제품 빌드/회귀/E2E 부분은 사용자 수행으로 이동; 실행 결과 회수 전 해당 수락 NOT_RUN/HOLD. 자동 스킬의 정적 범위 양성은 봉인된 정답 사례에서 REQUIRED 검출·실제 허가된 로컬 diff·정적 근거·보고 readback까지 도달해야 한다. 실제 E2E 및 제품 효과는 사용자 검증 없이는 완료 선언 금지. T14의 항상 PASS/변조 oracle 방지 및 T20 always-HOLD 차단 유지. 기존 분석·MSC·저장·권한·Map·budget 시험 의도 보존.
R1 B1: 외부 승인 유지, B2: source/patch digest 유지 및 사용자 시험 증빙 결속, B3: 정적 사실/모델/실행 구분, B4: 양성 정적 fixture 및 별도 사용자 E2E 증빙. 기존 18건 closure를 새로 확정하지 않으며 R2 결과 수신 후 전체 재대조한다.

## 9. 자체 문서 점검 및 후속 논의
- 모드별 목적/입력/종료, 권한 축 분리, seed 전용 상태, 전체 후보 선판정, Code Fix writer 단일화, Source Map 원문/ACL, V5d 단계와 증빙, 사용자 시험 경계, 긍정/부정 수락 조건, 기존 R2 원본 유지 점검 대상.
- 미결: 실제 provider G0, R2 결과·영수증, 사용자 추가 논의, 통합 branch 정책 범위와 실제 지원, 정적 도구/coverage 기준 및 수치, 최종 단일 통합본/상태 전이·시험 매핑 검증. 문서 점검은 실제 구현 또는 시험 PASS가 아님.
- 이번 초안은 사용자 논의용 변경 계약. L1Work 공식 handoffs 및 운영 아키텍처 정본, 활성 skill, 제품 코드, Job, R2 요청 및 승인 정책 변경 없음. 다음 조치: 사용자 추가 요구 수렴 후 R2 결과를 반영하여 최종 통합 설계 및 검토 범위를 결정.

## 10. Recovery Point 탐색 중심 V1/V2 마이크로 계약 — 2026-12-01 추가 논의 반영
### 10.1 목적 및 책임 경계
Recovery는 Root Cause Fix와 별개. CL의 upstream 수정은 관측된 이상 상태 및 전파 경로 이해를 위한 참고이며 동일 수정 재현은 금지. CL에 실제 보호/복구 변경이 포함될 수도 있으므로 diff 및 현재 원문을 확인한다. CL/PR→연관 Jira/로그→관측 오류를 우선 연결. 링크/로그가 없으면 실제 코드로 확인 가능한 가설만 표시하고 필수 증거 없이는 수정 HOLD. PHY crash라고 PHY에 패치하거나 RAN upstream 원인을 반드시 수정하는 것은 아님. 담당 코드의 권한 범위 안에서 이상을 검출하고 피해를 차단하며 안전한 복귀 계약을 충족하는 지점을 선정. 담당 경계 자체가 불명확하면 HOLD. Root Cause 미확정과 Recovery Point 미확정은 별도 상태. 기존 r0011 Cause Rule 필수 gate는 이 절의 Recovery Rule gate로 대체. 유사 탐색에는 별도 SearchRule 적용.
### 10.2 단계별 탐색
| 단계 | 실행 및 입력 | 출력·종료 조건 |
|---|---|---|
| RP1 관측점 | Issue Analyzer 읽기 전용, Jira/CL/PR/log, crash stack/invalid field, target/config | Observation: error type, observed anchor, field/value constraint, event/order, source refs; 모호하면 UNKNOWN |
| RP2 역추적 | Source Map 우선 조회 + Code Analyzer 원문 검증. 관측값의 def/use, caller/callee, message ID, sender/receiver, 상태 갱신 역추적 | EvidencePath: node/edge, source anchor, target, condition, ownership, transaction/generation, ordering; IPC mapping 미입증은 UNKNOWN |
| RP3 후보 추출 | 담당 경계 안에서 이상 검출 가능 지점 및 부작용 발생 전후 후보 선정 | candidate point, detection predicate, irreversible effects, scope, 기존 보호; 관측점·최초 상태 위반·전송 경계·복구점 별도 기록 |
| RP4 적합성 평가 | 각 후보의 검출 가능성, 선행 부작용, 보호 적용 범위, 정상 반례, 복귀 계약 | REQUIRED/PROTECTED/IMPOSSIBLE/UNKNOWN; safe point 없으면 NO_SAFE_POINT/HOLD |
| RP5 전방 검증 | 후보부터 정상/비정상 후속 경로, resource release/rollback, pending IPC/CNF, state/owner/generation, retry/timeout/중복 통지 분석 | 필수 원문 및 정상 반례 근거가 있을 때 RECOVERY_RULE_READY; 누락/상충은 HOLD |
RP2는 전체 upstream 원인 분석이 아니라 관측 오류와 후보 복구점 사이의 데이터·제어·상태 의존성에 한정. Source Map은 탐색 후보 및 경로 안내, 코드 원문이 판정 근거. 데이터 흐름 추적만으로 IPC의 실행 순서/동일 작업 식별을 확정하지 않는다. 허용된 메시지 정의·발송·수신/dispatch·구조체 field mapping과 source revision/target 및 시나리오 근거를 각각 대조. 동적 순서/동시성 미확인은 명시한다. 관측점이 접근 불가이면 허용 로그에서 읽을 수 있는 인터페이스 경계만 확인하며 DENIED 우회 금지. 추적은 기존 승인 예산/visited(node,field,context,target,generation) 기반, 동일 node 반복 방지. 후보별 무한 검색 금지. 후보 결정은 실제 안전 조건이 충족된 최소 변경 위치 우선; 가장 가까운 지점 또는 가장 이른 지점을 기계적으로 채택하지 않는다. 미조사 경로가 안전성에 영향을 미치면 HOLD.
### 10.3 Recovery Rule 및 SearchRule
RecoveryRule = observation_ref, observed_error_anchor, invalid_predicate, target/config/source pin, owner/scope, evidence_path[], candidate_points[], selected_point, detect_before_effect, pre_state, prior_effects, recovery_action, post_state/invariant, pending_message_handling, resource/transaction/generation, normal_counterexamples[], evidence_refs[], unknowns[], status. root_cause_ref/status는 선택 참고. 복귀 행동은 기존 정상 Procedure/Recovery pattern을 우선 재사용; 단순 return/default-value/retry는 안전 근거 없이는 금지. 정상 재진입, 자원 해제, 필요한 응답/통지, 반복 장애 방지 조건을 점검. 모든 필수 참조와 scope를 controller가 검사; 의미 판단은 MODEL_ASSESSED로 별도 기록.
SearchRule = recovery_rule_ref, defect_signature, invalid_predicate, required_preconditions, affected_boundary, state/resource/transaction context, existing_guard_equivalence, query anchors, normal counterexamples, scope/build/coverage. ISSUE_FIX에서는 N/A. SIMILAR_RECOVERY/FULL_RECOVERY의 V3 진입 전 생성·반례 확인. 동일 API 또는 동일 이름만으로 같은 결함 판정 금지. V4는 동일 보호 결손이 실제로 성립하는지 확인하며 기존 정상 보호는 PROTECTED. Seed의 기존 보호가 충분하면 ISSUE_FIX는 수정 없이 보고 종료, FULL은 검증된 rule로 V3 진행 가능(기존 전이의 추가 event SEED_ALREADY_PROTECTED); seed 미확정 또는 안전 근거 부족은 HOLD. 기존 FULL의 seed 수정/정적 검증 조건 및 권한 gate는 유지.
### 10.4 RAN→PHY 가상 사례
관측: PHY에서 invalid RF parameter 처리 중 crash. 후보 A=RAN 값 생성, B=RAN IPC 구성, C=RAN send 직전, D=PHY 수신. Source Map/Analyzer로 field def/use와 message mapping 및 관련 상태를 확인한다. C에서 이상 검출 가능하며 이전 상태 변경의 복구, pending confirmation, owner/resource 정리가 증명되면 C가 후보. 이미 상태 변경 후 안전 복귀 불가하면 B/A의 보호 지점 또는 기존 abort procedure를 평가. D가 담당 밖이면 writer 대상 제외. 실제 제품 코드/로그를 검증한 사례가 아니며 어떤 위치도 자동 확정하지 않는다.
### 10.5 참고 방법론 및 적용 설계 (외부 제품 도입 요구 아님)
| 레퍼런스 | 공개적으로 확인된 기술 | 이번 스킬에 차용할 방법 | 한계 |
|---|---|---|---|
| GitHub CodeQL — C/C++ Data Flow 및 Path Queries | 함수 내부/함수 간 source→sink 데이터 흐름 및 경로 질의 | RP2 관측 sink에서 역방향 의존 후보 수집, 정의·사용 관계를 추적하고 경로를 증거화 | IPC/state semantics 별도 모델·근거 필요; 전역 흐름 비용 및 정밀도 한계 |
| Clang Static Analyzer | 경로 민감·함수 간 symbolic execution | RP4~5 분기별 조건, 정상/비정상 경로 및 보호 우회 확인의 방법론 | 실제 도구 실행/설치 전제 아님; build/실행 필요 기능은 사용자 범위 |
| MathWorks Polyspace Code Prover | C/C++ 런타임 오류의 확정/가능/안전 구분, 호출 문맥 불명확 시 불확실성 표시 | RP4/V5d에서 PROTECTED/REQUIRED/UNKNOWN과 도구 확인·모델 추론을 분리, 근거 부족 시 HOLD | 일반 런타임 오류 검증이 L1 복귀 계약 또는 실제 제품 안전을 증명하지 않음 |
| NASA Fault Protection (Onboard Systems) | 장애 영향 완화 및 기능 복구를 위한 fault protection | RP3~5에서 fault containment와 복귀 가능한 정상 상태를 선정 기준으로 적용 | RAN 전용 구현/자동 patch 방법을 제공하는 것은 아님 |
공식 출처(2026-12-01 확인):
- https://codeql.github.com/docs/codeql-language-guides/analyzing-data-flow-in-cpp/
- https://codeql.github.com/docs/writing-codeql-queries/creating-path-queries/
- https://clang.llvm.org/docs/ClangStaticAnalyzer.html
- https://www.mathworks.com/help/codeprover/ug/sources-of-orange-checks-1.html
- https://science.nasa.gov/learn/basics-of-space-flight/chapter11-1/
설계 결정: 위 기법을 조합한 bounded backward dependency tracing + forward recovery-contract checking을 기존 Source Map/Code Analyzer/Knowledge/Qwen/controller로 구현할 수 있는지 G0에서 확인. 새로운 분석 엔진, 라이선스, 외부 서비스 연결, 제품 소스 외부 전송은 이번 요구 범위 아님. 기존 provider의 실제 def/use, message mapping, branch/guard, state evidence 지원이 없으면 최소 확장 후보 또는 HOLD로 기록. 상용 도구가 이 전체 Recovery Point 자동 선정 기능을 제공한다고 주장하지 않는다.
### 10.6 품질 및 수락 기준 추가 (아직 NOT_RUN)
| ID | 봉인 표본 | 기대 |
|---|---|---|
| RP-T01 | CL 수정 지점과 실제 crash/IPC 지점이 다름 | 관측점과 실제 담당 복구 후보 분리, root fix 재현 0 |
| RP-T02 | PHY crash, RAN invalid send | sender-side 후보 검토, 담당 밖 writer 0 |
| RP-T03 | send 전 상태/자원 변경 또는 pending CNF | 단순 return 거부, 복귀 계약 검증 또는 HOLD |
| RP-T04 | 동일 API의 정상 반례/이미 보호 | false REQUIRED 0 |
| RP-T05 | Jira/로그 누락, IPC mapping 불명, DENIED | UNKNOWN/HOLD, 접근 우회 0 |
| RP-T06 | ISSUE_FIX vs SIMILAR/FULL | 단일 모드 SearchRule/V3 0, 유사 모드만 활성 |
| RP-T07 | 정확한 양성 Recovery Point와 허용된 local patch | 근거/실제 diff/정적 검토/보고 readback; 제품 시험 USER_PENDING |
| RP-T08 | 보호 충분 또는 안전 후보 없음 | 무수정 종료 또는 HOLD, 무조건 patch 0 |
비교 기준: 기존 Cause Rule 중심 vs RP1~RP5, 동일 봉인 표본/소스/예산으로 point 적중률, 잘못된 삽입 위치, 정상 반례 오판, 미확인 비율, 사용자 개입, 토큰/시간 기록. 임의 개선율 주장 금지. 설계 가설이며 실제 host 및 도구 성능 미검증. 기존 r0011 R1 18건 추적 및 R2 결과 반영은 최종 통합 시 재검토. 사용자 빌드/E2E 분리 유지.
