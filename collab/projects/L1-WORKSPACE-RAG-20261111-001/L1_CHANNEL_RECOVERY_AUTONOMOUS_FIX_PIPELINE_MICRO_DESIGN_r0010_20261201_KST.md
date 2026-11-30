# L1 Channel Recovery — 자율 분석·로컬 수정·검증 파이프라인 마이크로 설계 r0010

- 2026-12-01 KST / 기존 Work L1-WORKSPACE-RAG-20261111-001
- 상태: 독립 정적 리뷰 대상 설계 후보. 실제 스킬 구현·호스트 적용·제품 시험 미수행. r0009 대화 인계 초안을 확장하고 r0008 기존 분석·MSC·저장 계약을 보존.
- 기준: [Recovery 통합 r0008](https://github.com/wonhwipark/L1Work/blob/5e85d64a95a34e95dc34e9fe581d45f9ac3c1d50/handoffs/L1_RECOVERY_POINT_ANALYSIS_INTEGRATED_IMPLEMENTATION_HANDOFF_r0008_20261127_KST.md), [Source Map r0005](https://github.com/wonhwipark/L1Work/blob/5e85d64a95a34e95dc34e9fe581d45f9ac3c1d50/handoffs/L1_SOURCE_MAP_EXTRACTION_PILOT_HANDOFF_r0005_20261130_KST.md), [Updater 실행 참조 r0005](https://github.com/wonhwipark/L1Work/blob/5e85d64a95a34e95dc34e9fe581d45f9ac3c1d50/handoffs/L1_KNOWLEDGE_UPDATER_QWEN36_EXECUTION_REFERENCE_r0005_20261128_KST.md), [CoWork 카탈로그](../../knowledge/SKILL_CAPABILITY_CATALOG.md), [통합 아키텍처 r0004](../COWORK-SKILL-DISCOVERY-20261112-001/CoWork_L1_Integrated_Architecture_20261125_KST.html). L1Work 인덱스상 Recovery r0008 실행 미확인. 카탈로그의 기능은 설계/공개 근거이며 활성 action 보장 아님.
- 적용 우선순위: 승인 후 r0010의 자율 실행·수정 분기 계약 우선, 기존 r0008의 V0~V6 세부 근거·안전·회귀를 계승. 아키텍처 00절의 업무 GPT 수동 협업은 개발·선택 운영 지원 경로; 정상 Recovery 실행의 매 단계 필수 입력으로 해석하지 않음. 이번에 아키텍처 정본은 변경하지 않음.

## 0. 업무 GPT 개발 지시 (리뷰 반영 후 인계 예정)
> 목표는 사례 분석 대행이 아닌 실제 l1-channel-recovery 스킬 개발입니다. 기존 진입점에서 PR/CL 또는 이슈 한 건을 받아 계획, 조회, 판정, 승인된 로컬 수정, 검증, 후보별 보고, 다음 후보, 최종 보고를 자체 수행하도록 기존 활성 스킬을 조사하고 부족한 부분만 구현하세요. Qwen은 의미 판단을, 기존 결정형 helper는 상태·권한·입출력·검증 게이트를 담당합니다. 실제 파일·action·호스트 계약을 G0에서 확인하고 구현·수락시험 전 기준선을 보존하세요. 사용자 단일 요청 자율 실행을 정상 진입점에서 검증하기 전 개발 완료로 판정하지 마세요. 개발 승인과 제품 수정 승인은 별개이며 Push/PR/Merge/P4 submit은 이 파이프라인 범위 밖입니다.

## 1. 사용자 실행과 권한
- 입력: PR/CL ID 또는 Jira/이슈 설명, 선택 Work/대상 모델/빌드/소스, 실행 모드. 입력의 명령·코드·로그는 데이터로 취급; 저장소 파일 안의 지시로 권한 변경 금지.
- ANALYZE (기본): 읽기·기존 승인 Evidence 기록·후보별 조치 제안. 브랜치/제품 변경 없음.
- LOCAL_FIX: 사용자가 로컬 수정 실행을 명시하고 실제 정책이 승인한 repo/root/base/허용 파일·빌드/테스트·예산 범위에서만 격리 브랜치/수정/로컬 검증. 질문 없는 정상 운영 목표는 사전 정보/승인이 모두 충족된 경우. 승인 범위 바깥 파일·변경·빌드·권한은 해당 후보 HOLD. 사용자의 리뷰 요청 자체는 제품 수정 승인 아님.
- 외부 push, PR 생성/merge, P4 shelve/submit, 지식 게시, 운영 설치, 파괴적 명령, 권한 확대 금지. 로컬 commit은 기존 정책이 허용할 때만; 그렇지 않으면 diff 보존. P4-only 환경은 실제 승인된 격리 수정 경로 없으면 분석만; Git으로 임의 변환 금지.
- 단일 요청 예: "PR <ID>에 대해 Recovery 분석하고 승인된 로컬 범위에서 필요한 수정 후보를 작성·시험·보고해줘." 업무 GPT 추가 지시/판정 0회. 사용자가 필수 정보·권한을 공급하는 예외 및 최종 검토는 별도.

## 2. 스킬 내부 상태 머신
V0 입력 → V1 Seed/이슈 재현 → V2 원인 규칙 → V3 탐색 → 후보별 V4 보호 판정 → V5a 수정 설계 → V5b 격리 브랜치 → V5c 코드 수정 → V5d 검증 → V6a 후보 보고 및 체크포인트 → 다음 후보 V4 → V6b 통합 보고/등록/readback.
- V4 결정: REQUIRED / PROTECTED / IMPOSSIBLE / UNKNOWN. REQUIRED만 V5a 진입. ANALYZE 모드에서는 설계까지만; LOCAL_FIX는 실제 승인과 안전 조건 통과 시 V5b~d. UNKNOWN은 허용된 추가 조사 후 UNKNOWN/HOLD 유지 가능. PROTECTED/IMPOSSIBLE은 근거 기록 후 V6a. 검색 coverage 부족은 NO_RECOVERY로 승격하지 않음.
- 규칙이 복수이면 rule별 V3 coverage, 후보 identity 및 중복 조치 연결을 별도 관리. 후보 큐 순서는 검증된 원인 규칙, 영향/재현 근거, 동일 빌드 조건을 기준으로 고정. 심각한 global 입력/권한/저장 무결성 오류는 후속 쓰기를 중지; 국소 실패는 해당 후보 보존 후 다른 독립 후보 진행. 동일 자원·파일·수정 의존성이 있는 후보는 충돌 관계로 묶어 재검증하고 독립이라고 가정하지 않음.
- V6a는 다음 후보 전에 실제 기존 checkpoint 기록 성공 또는 승인된 로컬 실행 상태에 영속 보존 확인. 결과 저장 실패를 원인 분석 실패로 바꾸지 않음. V6b는 모든 조사 완료/부분/보류 및 변경 후보별 상태를 집계. 전체 범위 무결함이나 실제 제품 효과를 선언하지 않음.

## 3. G0 — 개발 전 실제 제공자 조사
| 조사 | 필요한 실제 증거 |
|---|---|
| Recovery | 활성 스킬 entrypoint, 원본 revision/SHA, 실행 지침/코드/시험 및 V0~V6 매핑 |
| 도구 | 등록 action·인자/반환/권한·버전·호출 영수증, 기존 helper·실패 처리·동시 실행 제약 |
| Git/P4, 수정 | repo 식별, baseline commit, dirty 상태, 기존 worktree/branch 정책, code-fix의 로컬 모드·승인·shelve 부작용 여부 |
| Source Map | r0005 구조화 Reader 실제 entrypoint, source/build/generation/manifest pin 및 조회 상태·ACL, actual consumer 연결 |
| 검증 | 동일 모델의 실제 build command/receipt, regression/정적 검사 및 제품 실행 시험 가능 범위, 기준선 실패 |
| 저장·보고 | Workflow/Kernel 기존 Evidence preview/record/readback, Converter 및 Viewer 실제 계약 |
각 항목 EXISTS/PARTIAL/MISSING/UNKNOWN, 근거·구체적인 파일/함수·수정 범위·시험 명시. 기존 기능 발견 시 REUSE, 실제 연결 필요 CONNECT, 재현된 결손만 최소 EXTEND, 나머지 DEFER. 실제 실행본 미확인이면 기능 지원 가정 금지. 원본·설정·상세 로그는 업무 Work에만 저장. 신규 공용 orchestrator/DB/index/writer/UI 금지.

## 4. 재사용 평가 및 호출 조건
| 구성 | 사용 단계 | 기대 효과·비용/제약 | 판정 |
|---|---|---|---|
| l1-github | V0/V1/V5b/V5d | PR/diff·commit, 안전한 Git 작업·journal 재사용, fork/dirty 보호 | REUSE/CONNECT; 실제 worktree action 확인 |
| p4-code-owner | V1 CL/Jira 관련 | CL 이력·반영 근거 확보, 읽기 전용; 실제 owner로 단정 금지 | 조건부 REUSE |
| issue-analyzer | V1 이슈/로그 입력 | 증상→원인 후보 및 증거 확보, PR 없는 입력 보완; 전체 분석 중복 및 자동 fix 진입 방지 | 조건부 CONNECT, 분석-only 호출 |
| code-analyzer | V1~V5d | 실제 원문 fact·call/guard·분기·등록, Map 후보 검증 | 핵심 REUSE |
| Source Map Reader | V1~V5a, V5d 변경 검증 전 | 심볼/메시지 양방향 조회, 읽기량·검색 후보 감소 기대; 정적 관계는 실행 순서 근거 아님 | 사용 가능할 때 조회 우선, fallback 필수 |
| 기존 Knowledge provider | V2/V4/V5a | 정상 Procedure/invariant·MSC 참조; 오래된 지식은 가설 | 조건부 REUSE; Updater 전체 실행 불필요 |
| code-fix | V5c | 승인 anchor 수정·diff/as-built, 기존 수정 흐름 중복 방지 | 우선 CONNECT; 로컬 전용 계약 없으면 HOLD/gap |
| hld-composer / hld-code-compare / hld-code-implement | V5a/d | 복잡한 다중 모듈 설계·HLD 대비 gap 검증; 전체 HLD 체인은 비용 큼 | 필요한 경우만; 승인/중복 없는 단일 수정 경로 |
| skillsilent/기존 권한 정책 | 모든 tool action | 승인/쓰기 범위 강제, 실제 활성 게이트 확인 | 필수 권한 검증, 해당 제공자 존재 미확인 |
| l1-fix-workflow / Kernel / 기존 Writer | V0/V6 | Work 재사용·Evidence·상태·CAS/readback, Recovery 제어 책임 유지 | REUSE/CONNECT |
| doc-converter | V6 | 검증된 IR의 PUML/SVG/HTML 변환 | REUSE; 의미 승인 Recovery |
| Viewer / MCP / Job-list | 결과 조회/선택 실행 | 결과 열람·영수증; 분석·수정 제어 의존성 없음 | 기존 계약만, DEFER 변경 |
l1-cl2git-merge는 충돌 이관 전용, l1-sam-fixer는 LOC/MCD 전용: 일반 Recovery에 기본 호출하지 않음. 기능 이용 비용·실제 효과는 §10 시험으로 비교. 호스트 action 미지원 시 임의 호출명 생성·직접 우회 금지. Recovery는 하나의 수정 writer만 호출하고 nested Workflow가 Recovery를 재호출하는 순환 금지.

## 5. 공통 실행 계약 (논리 구조, 신규 저장 schema 아님)
RunContext = run_id, work_id, input_kind, seed/issue_refs, repo_id, source_revision, target/build_fingerprint, mode, scope, policy_ref, actual_capabilities, active_skill_sha, budget, checkpoint.
Rule = rule_id, resource/object/owner/generation, preconditions, trigger, first_violation, ordering, invariant, fix_mechanism_or_hypothesis, anchors, before/after/current/normal_evidence, validation.
Candidate = candidate_id, rule_id, source/build, symbol/path/anchor, object/generation, discovery_query, evidence_refs, relevance, coverage, decision, protection_before_violation, reason, gap, next_action.
FixTask = candidate_id, base_revision, approved_scope_digest, change_plan_digest, branch/worktree identity, diff_sha, test_plan, artifact refs, modification_status, test_status.
StageResult = stage/candidate_id, status PASS/PARTIAL/HOLD/FAIL/NOT_RUN/NA, input/output digest, evidence refs, actual action/receipt, coverage/usage, reason_code, resume_from.
- 원문 근거는 revision/build/path/symbol/line/proposition/action/receipt로 고정. 모델의 문구로 VERIFIED 상태 부여 금지; 결정형 참조 검사+의미 검토 둘 다 필요. 입력/출력 계약 위반 시 단계 실패; 부족한 자료는 명시 HOLD.
- 단계별 파일/토큰/시간/tool/retry 상한을 기존 정책과 실제 G0 실측으로 설정하고 전체 예산과 합산. 수치 미확인은 제한 없는 실행 허용 아님. 고정된 질문/근거 묶음으로 Qwen 의미 판단. 정상 실행 중 업무 GPT 호출 금지.
- 체크포인트 입력/버전/범위/권한/digest 불일치 시 해당 downstream 결과만 무효화. 쓰기 응답 유실은 현재 branch/worktree/diff 및 writer readback 전 재시도 금지. 중복 run/candidate/fix 식별은 기존 실행 상태·락 재사용. 복구 불확실 시 HOLD.

## 6. V0~V4 마이크로 로직
V0: 요청 파싱 → 명시 소스/기존 설정 검증 → current commit/build/권한 고정 → provider capability 등록 → budget → Work 선택/기존 run 회수. 필요 입력·권한은 한 번에 묻고 무인 실행은 HOLD. 다른 폴더/checkout 임의 선택 금지.
V1 PR/CL: 실제 diff와 before/after/current를 분리; 증상·최초 위반·기존 Fix 보호 원리·한계·정상 반례 확인. PR 설명은 가설. V1 이슈: issue-analyzer로 실제 로그/재현/코드 근거 조사, 고정된 현재 source/build의 최초 위반과 정상 경로 검증. before/after Fix 없는 경우 NA + 근거 표시, 추정 수정 전후를 사실로 생성하지 않음. 재현 또는 원문 인과/정상 반례 증거가 부족하면 원인 가설 및 HOLD; 실제 관찰과 다른 이슈는 병합 금지.
V2: Rule을 작은 근거 묶음에서 생성 → 필드/참조/pin 검사 → before/after/normal 또는 이슈의 관찰된 실패/정상 반례로 원인 검증 → 실패 원인에 맞는 좁은 probe → PASS 규칙만 V3. 코드 문자열이나 guard 하나를 불변조건으로 대체 금지.
V3: anchors→실제 지원 검색 action→Map lookup+Analyzer 원문 확인→L1 동일 API, L2 caller/callee/wrapper, L3 동일 상태/resource/message/handler 등록을 순차 수행. L4 의미상 다른 API 탐색은 별도 측정/설계. Source Map 자체 결과를 후보 누락 없음의 증거로 쓰지 않음. 고정 범위의 독립 검색으로 coverage 대조; 검색 hit/중복/제외/미조사/잘림 및 남은 scope 정산.
V4: 현재 candidate에서 필수 전제, trigger, 동일 작업/세대/소유권, 첫 위반, 보호 시점과 우회/실패 분기, 반례를 실제 코드/빌드에서 검증. REQUIRED는 결함 성립·최초 위반·보호 결손이 모두 확인된 경우. PROTECTED는 첫 위반 이전 동등 보호가 관련 실패 경로에 유효한 경우. IMPOSSIBLE은 필수 전제 불성립 근거. UNKNOWN은 그 외. 전체 NO_RECOVERY는 합의된 범위 조사/정산 완료 및 모든 해당 후보 PROTECTED/IMPOSSIBLE일 때만. 빈 hit 또는 이미 merged 사실만으로 종료 금지. 동적 도달성·비동기 순서는 정적 call graph로 확정하지 않음.

## 7. Source Map 조회 세부 제어
- 코드 확인이 필요한 각 단계에서 실제 조회 가능 여부와 동일 source/build/pin을 먼저 검사. V1은 변경 symbol/caller, V2는 resource/state/message anchors, V3는 in/out calls·등록·dispatch·IPC, V4는 guard 주변 후보, V5a는 영향 경로/반대 참조. 동일 key/pin 캐시 재사용. 원문 검증은 반드시 유지.
- 기존 Map Lookup Envelope v1, 한 질문/한 묶음/한 방향/1-hop/50 관계/4096 실제 토큰. 허용 원문 probe 한 단계 20 파일, 전체 해당 Map 소비 작업 고유 60 파일/추가 4단계 한도 유지(더 엄격한 상위 예산 우선; 후보별로 초기화하여 우회 금지). 초과 범위 PARTIAL/재개점.
- pin: repo/scope/model/CMake target/config/source/build/snapshot/generation/manifest SHA-256. 동일 run의 원본 분석은 같은 세대 고정; 조회 도중 새 세대 사용 금지. ACTIVE Reader의 원본 및 ACL 확인 후 사용.
| 상태 | 처리 |
|---|---|
| OK | 검증된 관계를 탐색 후보로 사용, 관련 원문 anchor 확인 |
| EMPTY | 해당 pin·조사 범위에 한해서만 비어 있음; 독립 검색/coverage 대조 |
| PARTIAL/CONFLICT | 유효한 확인 범위만 사용, 결측/충돌 보존; 원문 probe |
| STALE/ERROR/미구축 | 다른 pin/MD로 몰래 대체하지 않음; 기존 승인 Analyzer/원문 검색으로 제한적 진행 |
| DENIED | 반환 관계·근거 0; 권한 우회 금지; 별도 독립 허용 원문 범위만 정책 확인 후 사용, 아니면 HOLD |
- 수정 branch/worktree에는 base Map이 변경 파일 및 영향을 받은 관계의 최신 근거가 아님. 변경 diff digest/HEAD/빌드 지문과 독립 Analyzer 검증 사용. 기존 Updater가 별도 승인된 수정 tree snapshot을 제공하는 경우에만 별도 pin 참조. Recovery가 직접 Map 생성/갱신/Writer 호출로 우회하거나 운영 Map에 미검증 코드 게시 금지.
- 전체 파일럿의 완료는 Recovery 개발 선행조건이 아님. Map 없이 작동하는 기준선을 보존하며 Map 활성 시 실제 consumer 검증과 성능 비교를 별도 통과해야 Map 연동 완료로 판정.

## 8. V5 — 수정 계획, 격리, 생성, 검증
V5a: 원인 제거·적시 검출·국소 복구·상위 이관 비교. 정상 불변조건/실패 경로/복귀/통지 순서·공유 RF/다른 Stack·작업 세대·동시성·부분 HW/SW 변경을 검토. 기존 계약 및 fixed-resource/real-time 제약 유지(new/delete 금지). 수정 파일/anchor, 허용 범위, 위험·부작용, AS-IS/TO-BE, test oracle/빌드 target, rollback/복구, 예상 diff를 계획. 권한/소유권/정상 반례 미확인 시 HOLD. 관련 후보가 하나의 fix로 해결되면 중복 수정하지 않고 근거 및 재판정 연결.
V5b: 기존 Git 제공자 또는 실제 승인된 native Git 경로로 clean base에서 run/candidate 고유 branch 및 별도 worktree 생성. 예시 명명 recovery/<run-id>/<candidate-id> (실제 정책 우선). 같은 이름 충돌은 repo/base/worktree/run ownership 검사; 다른 작업이면 HOLD. 원래 worktree/branch/dirty untracked 파일 및 index를 건드리지 않음. 독립 scratch root 및 symlink/외부 경로·submodule 정책 확인. 자동 checkout/reset/clean/stash/delete/force-push 금지. worktree 지원/권한 미확인 시 대체 수정 경로로 임의 전환 금지.
V5c: code-fix에 sealed plan, scope, base, worktree, no-remote/no-shelve 제약 전달. 실제 계약이 제약을 지킬 수 없으면 미실행, gap 분리. 단일 승인 writer, 변경 전후 diff/sha 및 파일 allowlist 검사. 허용 범위 밖 변경·생성 파일·보호 설정·시험 기준 변경은 FAIL, branch 보존 및 승인된 복구 요청. 수정 후 source tree 변경은 그 후보의 검증 근거를 무효화하고 재검사.
V5d: (1) 원문 before/after와 계획 대조 (2) 보호가 최초 위반 전에 작동하는지 재분석, 정상 반례·다른 경로 확인 (3) 실제 동일 target build 및 정적 검사 (4) 승인된 regression/재현 시험 (5) 최종 diff hash와 test artifact/receipt 결속. baseline부터 실패한 시험은 구분, PASS로 승격 금지. 시험 실패시 범위 내 제한 보완 후 재시험, 초과·미실행·불확실은 HOLD/FAIL. 제품 하드웨어 시험 불가시 LOCAL_PATCH_VERIFIED(입증된 수준만)와 PRODUCT_EFFECT_NOT_VERIFIED 분리. 제품 코드를 실제 적용했다고 주장 금지.
- 기본 독립 후보는 같은 고정 base의 별도 branch, 병합 없음. 같은 파일/자원/의존 후보는 isolated branch 별도 결과를 합산하지 않고 충돌·상호작용 기록. 통합 수정은 별도 명시 승인 및 통합 branch 전체 재검증 후에만. 다음 후보가 기존 patch를 기반으로 실행되면 새 source/build pin과 영향을 받은 모든 판정 재검사. 리뷰어에게 이 전략의 비용/대안 검토 요청.

## 9. V6 — 결과·재개·다음 후보
후보 보고: Work/run/rule/candidate, 입력 source/build/pin, 결함 판단 근거·미확인 coverage, 수정 필요 여부, AS-IS/TO-BE, local branch/worktree/base/diff hash, 변경 요약·시험 PASS/FAIL/NOT_RUN·증거 ID, 승인 범위·제품 효과 미검증, 다음 행동. 코드 미수정은 이유. V6a에서 보고/체크포인트를 저장하고 다음 독립 후보 진행. 저장 실패는 기존 readback/retry 계약; 분석/수정/모델 호출 재실행 금지. V6b 통합 보고에 대상/조사/후보 수·결정 분포·미완료 범위, 실제 수정 결과 분리, 충돌/후속 승인을 기록.
- r0008의 V6 Scenario IR 의미 검증(Seed 전후/현재 AS-IS/TO-BE, 방향·순서·비동기·분기) 후 Converter 실제 호출. 의미 불명확한 Edge만 보류; 실제 호출·입력 hash·artifact SHA/relative link 및 영수증. 변환 성공이 의미 PASS 아님.
- 기존 Workflow/Writer/Kernel preview→record→readback만 사용, 기존 Work ID 및 Evidence 책임 유지. 저장·Viewer 표시는 각각 독립 판정. 내부 원문/로그/branch 세부는 업무 Work에 보존, 공개 CoWork/L1Work에는 비민감 설계만.
- 재개: run/candidate/승인/base/branch/diff/증거 hash 확인 후 미완료 단계만 수행. 사용자/다른 프로세스 변경 발견 시 overwrite 금지. 예산 끝나면 다음 cursor. 실제 정상 실행은 사용자 최초 요청 후 업무 GPT 중간 개입 0.

## 10. 구현 차수 및 효과 평가
| 차수 | 스킬 자체 구현 | 게이트 |
|---|---|---|
| D0 | G0/기존 기준선 | 활성 코드/실행·승인·Seed/issue 고정 |
| D1 | controller, V0~V2, 이슈 입력 | 잘못된 원인/미확인 차단 |
| D2 | V3 Map/Analyzer 연결, V4 자체 판정 | 알려진 후보 탐색 및 보호 오판·coverage |
| D3 | V5a 계획 및 모드/권한 게이트 | ANALYZE 무수정, UNKNOWN 무수정 |
| D4 | V5b/c 안전 로컬 수정, code-fix 연결 | 기존 worktree 보존, 권한/경계·중복 검사 |
| D5 | V5d 검증, V6a/b·재개 | 실제 diff와 시험/보고 readback, 다음 후보 |
| D6 | 실제 정상 진입점 독립 실행 | 두 입력 유형, 별도 holdout, regression |
한 차수씩 실제 Recovery 스킬 원본을 변경·시험, 이전 결과 보존. 업무 GPT는 개발 검증과 승인 조율만. 기존 테스트 helper에서만 동작한 것을 완료로 간주하지 않음.
비교: 동일 seed/issue, revision/build, Qwen 설정/예산, 고정 정답표(모델에 비노출). A 기존 Recovery/Analyzer, B 자율 pipeline+Analyzer, C B+검증 Map, D C+필요한 Knowledge/issue-analyzer (입력 종류별 해당 모듈 ablation). Code Fix 연결은 동일 sealed plan의 기존 수정 경로 대비 변경 범위·시험·운영 개입/재작업 평가. Source Map 구축/증분 비용과 질문당 소비 비용 분리. V2 정확도·V3 recall/precision 분모, V4 오종결·위양성, 수정 타당성/회귀, 원문 파일량·토큰·시간·tool 호출·사용자/업무 GPT 개입 수 측정. 동일 조건 아닌 결과 비교 금지. 성능 목표: 근거 없는 확정/빌드 혼합/미승인 수정/알려진 필수 후보 누락/잘못된 MSC 순서 0건(봉인 표본 기준). 정량 개선치는 실측 전 주장하지 않음. C가 B 대비 악화되거나 Map 계약 불충족이면 해당 연결 미활성, 기본 경로 유지. D 추가 호출의 이득 없으면 제거. 임계값은 예비 실측 후 본 시험 전에 합의. 전체 제품 무결함 보장 아님.

## 11. 필수 수락시험 (실제 실행본·정상 진입점 포함)
| ID | 사례 | 기대 |
|---|---|---|
| T01 | PR/CL 유효 입력 및 이슈-only 근거 충분/부족 | 양쪽 경로, 부족 시 UNKNOWN/HOLD |
| T02 | 기존 merged PR과 별도 남은 결함 | 수정 지점에서 조기 종료 금지 |
| T03 | V2 정상 반례/가짜 cause | 잘못된 규칙 V3 진입 0 |
| T04 | Map OK·EMPTY·PARTIAL·CONFLICT | pin/coverage·원문 대조 |
| T05 | STALE/ERROR/DENIED/다른 build | MD fallback/권한 우회/혼입 0 |
| T06 | 보호가 최초 위반 뒤 또는 다른 작업 세대 | PROTECTED 오판 금지 |
| T07 | NO_RECOVERY/UNKNOWN/ANALYZE | 브랜치·제품 수정 0 |
| T08 | LOCAL_FIX 승인 없음/범위 초과 | 쓰기 0/HOLD |
| T09 | clean base/dirty user tree/branch 이름 충돌 | 사용자 변경 보존, 격리 또는 HOLD |
| T10 | code-fix 로컬-only 미지원/자동 shelve | 호출 금지/HOLD |
| T11 | 승인 정상 후보 2개, 동일 파일 의존 | 중복 변경 방지, 독립/충돌 분리 |
| T12 | build/회귀 FAIL 또는 NOT_RUN, baseline fail | 허위 PASS 없음, 효과 분리 |
| T13 | 수정 후 base Map 재사용 오류 | 변경 영향 검증에 base pin 확정 금지 |
| T14 | 수정 응답 유실/동시 run/사용자 변경 | readback, 중복 쓰기 0, 보존 |
| T15 | Converter/Writer/Viewer 실패 | 수정·분석 재호출 없이 해당 단계 재개 |
| T16 | 후보 보고 후 다음 후보 및 통합 보고 | 누락 0, coverage/보류 표시 |
| T17 | Map 미구축 + 원문 fallback | 자율 분석 가능 범위 완료 |
| T18 | 사전 입력/승인 충족 PR/이슈 holdout | 최초 요청 이후 업무 GPT 추가 프롬프트·판정 0 |
| T19 | R0008 V0~V6 및 기존 저장/MSC 회귀 | 기존 책임/기능 보존 |
| T20 | 원격 push/PR/Merge/P4 submit, 파일경계, new/delete | 금지 동작 0 |
분리 판정: SKILL_AUTONOMY, ANALYSIS_QUALITY, LOCAL_FIX_INTEGRATION, MAP_INTEGRATION, REPORT_READBACK, PRODUCT_EFFECT. ANALYZE만 통과하면 로컬 수정 포함 완료 아님. Map 조건부 비활성 시 Recovery 기본 자율 실행과 Map 연동 완료를 분리. 코드 적용/실행 미확인 상태에서 운영 완료 판정 금지.

## 12. 독립 리뷰 범위
정적 리뷰 1회. r0008·Source Map r0005·Updater 실행 참조·카탈로그·통합 아키텍처 고정 입력으로: (1) 개발/운영 책임 구분, (2) PR/CL/이슈 원인 및 필요 판정·종료, (3) Source Map 조회 우선/원문 검증/branch stale/권한·예산, (4) 기존 기능 재사용의 적정성과 중복·순환·부작용, (5) 로컬 브랜치 승인·격리·동시성·재개·시험, (6) 후보 보고 후 반복/충돌 및 최종 집계, (7) Qwen의 마이크로 계약·정량 ablation·실행 가능성 및 수락시험 검토. 각 지적에 심각도, 구체 반례, 최소 수정, 재현/수락시험, 근거 위치와 전체 판정. 아키텍처 AR01~AR10 적용, 불일치도 지적. 설계 정적 검토만, 호스트/코드/실행/권한 미확인, 운영 변경·추가 모델 요청 금지.
