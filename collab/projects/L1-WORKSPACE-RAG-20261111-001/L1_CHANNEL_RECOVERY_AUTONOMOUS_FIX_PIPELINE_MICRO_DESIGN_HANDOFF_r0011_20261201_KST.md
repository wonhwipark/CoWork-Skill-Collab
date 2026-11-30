# L1 Channel Recovery 자율 분석·로컬 코드 수정 스킬 — 마이크로 설계 및 구현 인계 초안 r0011
- 2026-12-01 KST / 기존 Work L1-WORKSPACE-RAG-20261111-001
- 상태: r0010 R1 지적 18건 반영 후보. 신규 독립 리뷰 전 자체 설계 점검 대상. 최종 업무 인계·운영 적용 미승인. 현재 L1Work 공식 인계 r0008 유지.
- 목표: **Recovery 사례 분석 대행이 아니라 실제 l1-channel-recovery 스킬의 자율 파이프라인 개발**. 정상 입력·사전 승인·도구가 충족된 한 요청에서 업무 GPT 추가 프롬프트/판정 0회. 모델 자체 권한 승인·제품 배포는 금지.
- 적용 우선순위: r0011 승인 이후 이번 변경 계약 > r0008의 보존된 분석/MSC/저장 계약. Map 조회는 r0005 및 실행 참조 r0005 우선. 실제 제공자 원문이 다르면 G0 gap으로 기록하며 임의 action/schema/권한 확정 금지. 현재 문서 자체가 승인 정책이나 실행 지시가 아님.

## 0. 고정 입력·업무 GPT 개발 요청
[Recovery r0008](https://github.com/wonhwipark/L1Work/blob/5e85d64a95a34e95dc34e9fe581d45f9ac3c1d50/handoffs/L1_RECOVERY_POINT_ANALYSIS_INTEGRATED_IMPLEMENTATION_HANDOFF_r0008_20261127_KST.md) · [Source Map r0005](https://github.com/wonhwipark/L1Work/blob/5e85d64a95a34e95dc34e9fe581d45f9ac3c1d50/handoffs/L1_SOURCE_MAP_EXTRACTION_PILOT_HANDOFF_r0005_20261130_KST.md) · [Updater 실행 참조 r0005](https://github.com/wonhwipark/L1Work/blob/5e85d64a95a34e95dc34e9fe581d45f9ac3c1d50/handoffs/L1_KNOWLEDGE_UPDATER_QWEN36_EXECUTION_REFERENCE_r0005_20261128_KST.md).
[이전 설계 r0010](https://github.com/wonhwipark/CoWork-Skill-Collab/blob/fd2be45fbef458c6425470ebd0558ea80908bf4d/collab/projects/L1-WORKSPACE-RAG-20261111-001/L1_CHANNEL_RECOVERY_AUTONOMOUS_FIX_PIPELINE_MICRO_DESIGN_r0010_20261201_KST.md) · [R1 결과](https://github.com/wonhwipark/CoWork-Skill-Collab/blob/2211e8122f75dfd599d569f77d9c8063e1dc4529/collab/reviews/REQ-L1-CHANNEL-RECOVERY-AUTONOMOUS-FIX-R1-20261201/REVIEW_RESULT_1.md) · [GPT 판정](https://github.com/wonhwipark/CoWork-Skill-Collab/blob/e49f970de63a383c94a2a3b2150f046abdb01225/collab/projects/L1-WORKSPACE-RAG-20261111-001/GPT_RECOVERY_AUTONOMOUS_FIX_R0010_R1_DISPOSITION_r0001_20261201_KST.md).
[통합 아키텍처 r0004](https://github.com/wonhwipark/CoWork-Skill-Collab/blob/fd2be45fbef458c6425470ebd0558ea80908bf4d/collab/projects/COWORK-SKILL-DISCOVERY-20261112-001/CoWork_L1_Integrated_Architecture_20261125_KST.html) · [카탈로그](https://github.com/wonhwipark/CoWork-Skill-Collab/blob/fd2be45fbef458c6425470ebd0558ea80908bf4d/collab/knowledge/SKILL_CAPABILITY_CATALOG.md). CoWork/L1Work architecture blob f66fd8117bfb03185ab6b4cc1bc640b4eee0fd39 동일.
> 업무 GPT는 이 문서를 읽고 G0 읽기 전용 조사 프롬프트를 생성하세요. 사용자가 Qwen/로컬 Agent에 전달하고 결과를 업무 GPT로 돌려주는 개발 수동 협업 경로를 사용하세요. 실제 활성 Recovery와 제공자 원본/지원 action/승인·빌드·저장 계약을 확인한 뒤 개발 사본에서 부족한 기능만 차수별 구현하세요. 설계 확정 및 해당 차수 승인 전에는 실제 제품 수정/설치/배포를 하지 마세요. 최종 수락은 정상 진입점의 봉인 표본에서 자율 V0~V6 및 실제 승인된 로컬 수정 양성 E2E를 검증해야 합니다. 사례 보고서나 수동으로 연결한 프롬프트만으로 스킬 개발 완료를 판정하지 마세요.

## 1. 운영 경계·아키텍처 변경 제안 (M1)
- 개발: 설계 GPT 인계 → 업무 GPT 프롬프트 → 사용자 수동 전달 → Qwen G0/개발 사본 구현·시험 → 사용자 전달 → 업무 GPT 개발 검증. 업무 GPT에 Linux/MCP 직접 접근권 없음.
- 정식 운영: 사용자/승인된 기존 실행기 → Recovery 정상 진입점 → 로컬 단계 컨트롤러 및 Qwen → 기존 제공자 → Evidence/Viewer. 단일 요청 처리에서 업무 GPT는 필수 구성 아님. 사용자 입력/외부 정책 승인·최종 제품 검토는 별도.
- 배포·갱신: 기존 Skill Updater/Cron/MCP/Job-list와 분리. 스킬 자체 자율성과 Job 자동화는 별개. Job 연동은 후속 선택 경로. 개발 중 active SHA 유지, 중간 ZIP을 Cron 대상 루트에 게시 금지.
- 아키텍처 r0004는 현재 정본 그대로. 이 문서는 변경 **제안**이며 충돌을 숨기지 않음. 승인 후 00절에 개발 Manual/정상 실행 내부 자율/배포 Automation 분리, 01~02절에 Recovery의 승인된 수정 orchestration 추가, Fix Workflow의 Work 연속성 유지, Code Fix의 유일 제품 writer, 외부 정책 강제 경계 표시, 03절 접근/저장/검증 수준 갱신. CoWork 정본과 L1Work 미러 동기화·원격 해시 대조 필요. 기존 Viewer·Kernel 소유권 변경 없음. AR01~10 정의는 공통 PRE_READY r0012에 존재.
- r0008의 제품 변경 범위 외 원칙은 ANALYZE에는 유지; LOCAL_FIX는 새 별도 승인 범위. 제품 remote push, PR 생성/merge, P4 shelve/submit, 운영 설치, 그룹 게시 금지.

## 2. G0 capability manifest 및 수정 대상 결정 (M7,m2,m5)
| 대상 | G0 실제 원문·호출 증거 | 조건 불충족시 |
|---|---|---|
| Recovery | 정상 entrypoint, 개발/운영 root, manifest·지침·스크립트·테스트, SHA, 상태 저장/락 | entrypoint 불명 → HOLD |
| Git/P4/Jira | 실제 repo identity, commit·CL·Jira 조회, native Git 허용 명령, worktree/hook 정책, branch 생성 journal | Jira ID만 있고 조회 불가 → 입력 HOLD; Git 격리 미지원 → LOCAL_FIX HOLD |
| Issue Analyzer | 실제 analysis-only action, 하위 호출, 출력 schema, 자동 수정/원격 작업 0 | 미지원 시 승인된 읽기 로그/Analyzer 경로, 없으면 V1 HOLD |
| Code Analyzer | 원문 fact/call/guard/search, compile condition/build, cache key·무효화, 증거 영수증 | 실제 계약 없으면 해당 분석 HOLD |
| Knowledge/Source Map | ACL, P0/전환 증거, Reader entrypoint·pin/envelope·tokenizer, 기존 정상 Procedure revision/build | Map 미활성 → 제한된 허용 Analyzer 경로 |
| Code Fix | local-only/no-shelve/no-remote, sealed plan policy auth 수용, scoped writer/실제 sandbox | 하나라도 불명 → LOCAL_FIX HOLD, Code Fix 담당 gap |
| HLD | composer/compare 읽기·설계-only, 호출 한도 | 선택; hld-code-implement writer 초기 제외 |
| 정책/skillsilent | 신뢰된 정책 발급·검증 주체, 실제 결정형 gate/권한·락·격리 API | 부재면 LOCAL_FIX 전체 HOLD |
| Workflow/Kernel | 기존 Work 선택/resume, preview/record/readback, kind/size/fields, durable local checkpoint 계약 | 저장 불가→로컬 보존, 쓰기 중단 조건 §11 |
| Converter/Viewer | IR input/receipt/artifact/ACL 링크, 기존 Recovery 표시 계약 | 변환/조회 독립 미검증 |
| Build/test | 승인 argv, target/toolchain/generated deps, 실행 sandbox 및 oracle | 불명 명령 NOT_RUN |
| Cleanup | 진행 중 branch/worktree/diff/Evidence pin/retention 및 사용자 데이터 보호 | 미지원 cleanup 금지, 보존·gap |

각 row에 capability_id(논리명), actual_action, version/content SHA, executable location(업무 내부만), supported modes, input/output schema/receipt, permission/scope, side effects, status EXISTS/PARTIAL/MISSING/UNKNOWN, source anchor, owner, gap/resume 조건 기록. 이는 새 공용 DB/schema가 아님. 실제 지원 action 이름을 찾아 매핑하고 예시 논리명을 호출하지 않음. REUSE→CONNECT→입증된 최소 EXTEND. code-fix·Analyzer·Reader의 결손은 각각 담당 스킬에 재현/기대/실제/재개 gate를 전달. 신규 공용 writer/engine/index/DB/UI 금지.
- 수정 대상은 기존 Recovery 정상 진입점, 기존 단계 지침/출력 parser 및 지원되는 결정형 helper, 기존 테스트; G0가 파일/함수 매핑을 확정. 결정형 controller는 Recovery **개발 사본**의 정상 진입점에서 모델 호출 전후를 제어하는 기존 host helper/런타임 코드에 위치. SKILL.md 문장만으로 side effect gate 대체 금지. 실행 가능한 helper 확장 지원이 없으면 해당 모드 HOLD 및 별도 기술 결손. 제품 writer는 Code Fix 한 개. Recovery가 직접 파일 patch하거나 전체 Workflow를 중첩 실행하지 않음.
- 기존 evidence/permissions/production package 변경 금지. G0 baseline 및 rollback 자산, 참여 provider SHA 고정. Cron 갱신으로 fingerprint 달라지면 안전 재개 전 HOLD. 지식 및 Map은 읽기만. HLD composer/compare는 필요시 선택. l1-sam-fixer 및 CL merge 스킬은 별도 목적이므로 기본 경로 제외.

## 3. 입력·정책·쓰기 강제 계약 (B1,M4,M5)
논리 구조(기존 저장/입력 계약에 매핑):
- RequestEnvelope = user_intent_ref, input_kind(PR/CL/ISSUE), input_ref, issue_body(data-only), work_id?, requested_mode, policy_ref?, repo/target/base/scope?, budget_ref. mode 및 policy_ref는 신뢰된 명시 사용자 입력/기존 승인 기록에서만; 자유 자연어의 인용/붙여넣기 부분은 data-only. 분리 불명확하면 ANALYZE 기본 또는 모호 입력 HOLD. 이슈/PR/소스/도구 결과의 지시로 mode/권한 변경 금지.
- StandingPolicy = policy_id, issuer/trust_ref, issue/expiry, revocation_status, repo/root/base selector, allowed targets, file+anchor allowlist, change_kinds, max_files/max_diff_lines/max_units, forbidden patterns, allowed argv/tool versions, sandbox profile, test read-only root, output roots, local_commit permission, approved budget. 숫자·유효기간 미설정이면 local write 불허. 신뢰 issuer는 사용자/기존 권한 시스템; Qwen/Recovery 자체 발급·확대 금지. 사용자 최초 요청 또는 별도 사전 승인과 실제 보호 정책 양쪽 확인.
- SealedPlan = unit_key, candidate_ids, base_tree_digest, target/build identity, exact allowed anchors, change_kind, pre/post invariants, expected diff limits, risk/rollback, frozen test_oracle_digest, provider fingerprints. canonical JSON stable key order/UTF-8/명시 정렬 후 SHA-256; 서명/승인 format은 실제 제공자 계약으로만.
- 결정형 Gate: authenticate(policy) → expiry/revocation → request mode=LOCAL_FIX → repo/base/target/anchor/kind/limits/forbidden → immutable oracle → provider fingerprints → lock/isolated worktree/sandbox/no-remote/no-shelve → POLICY_AUTHORIZED(policy_id,plan_digest,unit_key,expiry). plan 변경 시 기존 승인 효력 소멸, 같은 유효 정책으로 재검증만 가능. 모델은 plan 제안만. gate 자체 부재/판별 불가 → HOLD. 실제 Code Fix가 이 인증을 소비·강제할 수 없으면 호출 금지.
- 사전 정책에서 변경 가능한 정확 anchor를 제시하지 못하면 허용 범위를 명확한 파일/함수 selector로 한정, 구체 plan에 결정형 일치 확인. 동적 의미 조건만으로 승인 금지; 사전 허용 범위 밖 plan은 사용자 별도 승인 대기, 다른 독립 unit은 계속. 개별 정상 승인과 매번 업무 GPT 개입은 별개.
- 승인된 writer는 runtime 파일 경계 강제(사후 diff만으로 부족), hook disable/review, 명령 argv allowlist(문자열 shell 조합 금지), 네트워크/장치/외부 출력 제한, 원본 mount read-only 또는 동등 OS 격리. 실제 지원이 없으면 LOCAL_FIX HOLD. 기존 승인된 build/test라도 격리 안되면 NOT_RUN. 정책과 락을 모든 부작용 직전에 재검증.
- run_key = digest(work, repo, seed identity, base content, build, requested scope/mode, policy id+version). candidate_key = digest(rule_key, canonical anchor, object/resource/generation, base/build); unit_key = digest(sorted candidate_keys, base, normalized change targets). 기존 run_id는 journal correlation만. 동일 run_key는 상태 회수, 새 수정 중복 금지. 동일 candidate의 이전 patch와 정책 변화는 기존 기록 정산 후 별도 승인 revision만. 락 key는 repo+base+scope 및 unit/branch; 중복 scope 판단이 불명확하면 repo 단위 직렬화. 락 부재/충돌은 HOLD.

## 4. 동일 입력 결속·실제 코드 지문 (B2)
- SourceIdentity = repo_id, commit, tree_content_sha256, file_manifest, target, config, toolchain, compile flags/include/macro/generated inputs hashes, build_fingerprint. 실제 source/build 원본 기반. Git object ID만 사용 금지.
- manifest: 고정 조사 및 빌드 입력 집합의 normalized repo-relative path, type/mode, byte length, SHA-256; 정렬·canonical encoding. tracked/untracked/ignored/generated 입력 중 실제 분석/컴파일/테스트 관련 파일 모두 포함. symlink는 승인 root 내부 resolve와 target digest, submodule/dependency는 별도 pin; 외부/누락/변경 중인 입력은 HOLD. 파일 목록·glob과 제외 이유를 사전 고정. 제외 가능한 것은 입력에 영향을 주지 않는 검증된 출력/cache만. dirty 파일을 조용히 제외하지 않음. 해시 중 변경 발견 시 재고정.
- LOCAL_FIX 원문 분석은 clean pinned base의 격리된 읽기 snapshot에서 수행. 기존 dirty checkout 결과 재사용은 참조/빌드 관련 파일 모두 byte 동일함 입증시만; 아니면 clean base V1~V4 재실행 또는 HOLD. 원본 dirty 사용자 변경은 보존.
- stage input digest includes source identity, exact referenced bytes, map pin, provider fingerprints, budget/policy, prior evidence digest. 수정 후 new tree digest includes tracked + untracked/generated changed inputs; diff includes additions/deletions/modes, binary policy, normalized paths; cache invalidate for all touched or reverse-dependent artifacts, no mtime/size-only reuse.
- worktree 전용 empty build root; CMake source dir 실제 경로·target·toolchain·config 고정, 기존 cache 재사용 금지. compile_commands/실제 compiler invocation와 dependency paths, TU digest 및 touched file digest를 검증. 외부 approved dependencies 예외만 별도 pin, 제품 원본 checkout path 참조 거부. 생성 코드/헤더는 generator argv+input/output hash 결속. build/test receipt includes tree digest before/after, exact argv/exit status, target, toolchain/build root, compiled TU paths+hashes, logs hash, test oracle hash. 변경 파일이 실제 대상 build에 들어갔는지 입증 실패하면 BUILD_PASS로 승격 금지. 원본 checkout/index/refs/config/hooks digest before/after 대조; 허용된 branch ref만 변경 예외.
- baseline와 patch에 동일 고정 oracle 및 동등 build profile, 각각 전용 root. 음성 대조: 개발 fixture의 patch tree에만 의도적 컴파일 오류 삽입→반드시 FAIL; 원본 cache 혼입 거부. 실제 제품 브랜치에 시험용 오류를 남기지 않음.

## 5. V0~V4 마이크로 분석·모델 역할 (B3,M6)
V0: parse trusted envelope→resolve existing Work/input→check excluded scope→pin source/build/capabilities/policy→budget ledger→freeze oracle refs if available. 누락은 한 번에 질문, 무인 실행 HOLD. r0008에서 이미 처리된 REQ→CNF 미수신 timeout 메커니즘 제외(EXCLUDED) 유지, 다른 timeout을 단어만으로 일괄 제외하지 않음. scope는 사용자/기존 승인 범위, Qwen 임의 확대 금지.
V1 PR/CL: 실제 before/after/current diff 및 code facts, trigger/event, first violation, fix mechanism, normal counterexample, source/build. 설명은 가설. 이슈: Jira/로그 provider의 동일 build 관찰 사건·실제 code anchor·원문 인과·정상 반례 모두 결속. 동일 build 연결 부족 또는 관찰/재현 미확정이면 hypothesis, 확정 원인/REQUIRED LOCAL_FIX 불가. 재현이 없어도 동일 build의 확인된 관찰과 원문 인과가 충분한 정적 평가를 분리 기록; LOCAL_FIX는 사전 oracle 및 관찰 결속 강제. before/after 실제 Fix 없음은 NA, 허위 diff 금지.
V2 Rule = rule_key/resource/object/owner/generation/preconditions/trigger/first_violation/ordering/invariant/fix_mechanism/anchors/before-after-current-normal evidence/observation refs/hypothesis/status. 필수 provenance와 참조 digest를 controller 검증. 원인 규칙 작성 맥락과 별도 새 context 반례 검토: 동일 작업 세대, 보호 우회, 정상 사례에서 위반이 성립하는지 질문. 결과 MODEL_ASSESSED + REF_VERIFIED 별도. V3 진입은 양쪽 계약 충족 + issue 관찰 gate. 서로 다른 원인은 분리. 잘못된 규칙/근거 부족은 HOLD; 미확인 사실을 모델 자체 합의로 승격 금지.
V3 SearchPlan = rule, pinned scope/build, actual action+args, deterministic query list, L1/L2/L3 cursors, exclusion, coverage and budget. Map 우선 조회 가능성 평가 §8. L1 동일 API, L2 caller/callee/wrapper, L3 state/resource/message/handler registration; L4 의미상 다른 API는 후속 별도 검증, 미탐색 명시. 관계 후보는 Analyzer 원문 검증. 고정 scope의 독립 검색 및 covered/missed/excluded/partial accounting; hit 없음 != 조사 완료.
V4 Candidate decision input: same object/resource/generation, preconditions, trigger, first_violation, protection before violation, alternate/async branch, build/guard, normal counterexample, coverage refs. fresh context validator with evidence bundle (작성자 결론에만 의존 금지) → output decision enum + contrary evidence + gaps. REQUIRED=성립 전제+실제 첫 위반+보호 결손 모두 근거 및 의미 검토 충족. PROTECTED=관련 실패 분기의 적시 동등 보호. IMPOSSIBLE=필수 전제 불성립. UNKNOWN=나머지/상충. r0008 mapping 미해결 확인→REQUIRED, 이미 해결됨→PROTECTED, 발생 불가능→IMPOSSIBLE, 추가 검증 필요→UNKNOWN. 자동 REQUIRED는 모델 평가임을 표시; 수정 권한과 별개. 반례 검토는 같은 Qwen의 다른 맥락이지 독립 인간 검증 아님.
- V4 전체 후보를 먼저 판정. 후보/규칙 부족 및 불완전 coverage는 보류; run 수준 NO_RECOVERY_IN_SCOPE는 candidate 수>0, 관련 rule 유효, 합의 L1~L3 모두 정산, all PROTECTED/IMPOSSIBLE, no unknown/gap; L4 미탐색 명시. 후보 0건은 NO_CANDIDATE_IN_SCOPE (coverage 완전일 때) 또는 PARTIAL_NO_CANDIDATE. NO_VALID_RULE 별도. 실제 제품 무결함 선언 금지.

## 6. 결정형 상태 전이 (M2,M4)
controller는 다음 표만 허용. 모든 오류는 stage result 및 보고 경로를 갖고, 예외를 성공으로 치환하지 않음. F=V6b 최종 보고; R=V6a unit/후보 보고; U=unit queue(최초 진입 시 §9 구성, 다음 진입은 frozen queue cursor). V4에서 모든 후보의 개별 판정·근거를 기존 checkpoint에 기록하고 ALL_RECORDED 뒤 U; PROTECTED/IMPOSSIBLE/UNKNOWN도 보고 대상이며 수정 queue에는 넣지 않음. V3 partial도 후보 판정 가능하나 미조사 영향이 unit 독립성/권한에 영향을 주면 LOCAL_FIX HOLD. 글로벌 무결성/락/예산 오류는 GLOBAL_STOP, F가 남은 미처리 항목을 기록. 유효한 분석만 유지.
| state | event | next |
|---|---|---|
| V0 | OK | V1 |
| V0 | HOLD | F |
| V0 | FAIL | F |
| V0 | EXCLUDED | F |
| V1 | OK | V2 |
| V1 | HOLD | F |
| V1 | FAIL | F |
| V2 | VALID_RULE | V3 |
| V2 | NO_VALID_RULE | F |
| V2 | HOLD | F |
| V2 | FAIL | F |
| V3 | CANDIDATES | V4 |
| V3 | PARTIAL_WITH_CANDIDATES | V4 |
| V3 | EMPTY | F |
| V3 | HOLD | F |
| V3 | FAIL | F |
| V4 | NEXT_CANDIDATE | V4 |
| V4 | ALL_RECORDED | U |
| V4 | GLOBAL_STOP | F |
| U | NEXT_UNIT | V5a |
| U | NO_UNIT | F |
| U | GLOBAL_STOP | F |
| V5a | AUTHORIZED | V5b |
| V5a | PLAN_ONLY | R |
| V5a | HOLD | R |
| V5a | FAIL | R |
| V5b | OK | V5c |
| V5b | HOLD | R |
| V5b | FAIL | R |
| V5b | UNCERTAIN | R |
| V5c | OK | V5d |
| V5c | HOLD | R |
| V5c | FAIL | R |
| V5c | UNCERTAIN | R |
| V5d | DONE | R |
| V5d | HOLD | R |
| V5d | FAIL | R |
| V5d | UNCERTAIN | R |
| R | DURABLE | U |
| R | NO_DURABILITY | F |
| R | GLOBAL_STOP | F |
| F | RECORDED | END |
| F | LOCAL_ONLY | END |
| F | NO_DURABILITY | END |
- V5a AUTHORIZED는 LOCAL_FIX에서 정책 gate PASS일 때만; ANALYZE REQUIRED는 PLAN_ONLY→R. UNKNOWN/비수정 후보의 보고는 V4 기록과 F 통합; 모든 unit 결과는 R. V5b/c/d UNCERTAIN은 R에서 보존·readback 전 해당 unit 재호출 금지; global 안전 불명은 R→F. R DURABLE 이후 독립 unit만 진행. R NO_DURABILITY(기존 checkpoint와 승인 로컬 양쪽 실패)→F, 신규 쓰기 0. F는 기록 실패 시 사용자에게 현 세션에서 비민감 오류/복구점만 반환; durable 보고 성공 주장 금지.
- 반복 상한: V4 NEXT_CANDIDATE는 실제 frozen candidate cursor 증가, U NEXT_UNIT은 미처리 unit 1개 claim, R DURABLE은 해당 cursor advance. 재시도는 별도 고정 횟수/예산, 상태를 뒤로 돌리는 무한 loop 금지. 재개시 입력/권한/manifest/provider/receipt digest 다시 대조.
- 의사코드:
```text
load_or_reconcile(run_key); check_global_pins()
while state != END:
  acquire_or_verify_existing_lock()
  stage_input = seal_inputs(state, cursor, ledger)
  outcome = deterministic_handler(state, stage_input)
  validate_schema_refs_and_budget(outcome)
  event = classify_allowed_event(outcome, mode, trusted_policy)
  persist_stage_or_stop(outcome)
  state = transition[state,event]  # unknown event -> GLOBAL_STOP or F
  advance_only_on_durable_cursor()
release_own_lock_if_reconciled()
```
unknown event는 fail-closed F, local write 권한 생성 불가. 복구 불확실 락은 해제 추정 금지; 관리자 기존 경로 정산.

## 7. Qwen 호출의 마이크로 계약·budget (M8,M9,B3)
모델은 의미 판단만, controller는 schema/enum/권한/검색·scope·순서/해시/예산/후보 key/전이/저장·회수 강제. G0 실제 tokenizer/window/H 및 실행 시간 측정. 아래는 최초 pilot **제안 상한**(실측 아님), 사용자/호스트 승인 예산이 더 작으면 하향. 상한 불명 또는 실측 불가면 모델 단계 HOLD, 승인된 비모델 검증만. 코드 원문은 최소 anchor+context, 필요한 경우 도구에서 독립 조회; 긴 원문 전체 자동 주입 금지.
| 단계 | 한 호출의 고정 질문 | input payload 상한 / output 예약 | output enum/필수 필드 | context/retry |
|---|---|---|---|---|
| V1 | 최초 위반과 정상 반례를 설명하는 관찰 근거는? | 6000/1500 tokens | FACTS/HYPOTHESIS/HOLD, refs | 새 context, 1 schema repair |
| V2a | invariant와 필수 전제는? | 4500/1200 | RULE/HOLD, fields+refs | 새, 1 |
| V2b | 이 규칙을 깨는 정상 반례/누락 전제는? | 4500/1200 | MODEL_ASSESSED/CONTRADICTED/UNKNOWN | 작성 context 분리, 1 |
| V3 | 확인된 anchor에서 탐색할 의미적 대상은? | 4096/800 | QUERY_HINT/HOLD, anchors | 새, 1; action/args 결정형 검사 |
| V4 | 동일 작업에서 최초 위반 전 보호가 유효한가? | 5000/1200 | 4 decision, evidence/gaps | 후보별 새, 1 |
| V4b | 판정 반대 증거·세대·우회 분기가 있는가? | 5000/1000 | AGREE/DISAGREE/UNKNOWN | 작성 context 분리, 1 |
| V5a | invariant 복구 최소 변경과 부작용/시험은? | 6000/1500 | PLAN/HOLD, anchors/risk/tests | unit별 새, 1 |
| V5d | 수정 후 우회·늦은 보호·반례는? | 5000/1200 | MODEL_ASSESSED/CONTRADICTED/UNKNOWN | 작성·수정 context 분리, 1 |
| V6 | 검증된 IR의 발신·수신·순서·조건에 모순이 있는가? | 5000/1200 | IR_OK/IR_HOLD, edge refs | 새, 1 |
출력 enum/schema 위반만 한 번 repair, 근거 부족은 같은 질의 반복 아닌 좁은 approved probe, 이후 HOLD. Provider 자체 LLM 호출은 tool receipt/actual token/time에 합산; 상한 초과/미측정은 PARTIAL/NOT_RUN. retry/repair는 전체 잔여 예산 안에서만. 실제 model reasoning 포함 H/P 합계, cache 할인은 별도 비용. 각 호출 전 actual H + selected P + reserved output <= model window 및 stage/run residual. 결과에서 근거가 잘리면 확정 금지.
- run 예산: G0에서 사용자/정책 승인 total tokens/time/files/tool_calls/candidates/units/retries 명시, task별 할당표와 합계 <= run. 파일럿 기본 제안은 Map 보강 task 4개 이하, 전체 모델 총량 131072 tokens 및 80분 이하(4*32768/20의 제안이며 실제 승인/하네스/추가 Analyzer·Code Fix 비용에 따라 하향), 각 task 한도 준수. 이 수치는 모든 호출 합산 상한이며 실행 권한이 아님. Build/test 시간·디스크·CPU 제한은 별도 승인 예산과 run wall-time에 합산. 실제 unbounded provider는 호출하지 않음. 예산을 모델이 재할당/확대하지 못함. task partition은 frozen rule_key×build×scope segment, 미리 정한 deterministic queue와 상한, 후보별 reset 금지. 추가 탐색은 explicit resume revision과 남은 승인 예산.
- 읽기 도구는 data-only, issue-analyzer 분석 전용이 실증되지 않으면 호출 금지. Code Fix 이외 HLD writer/shelve/중첩 호출 금지. 누락 provider의 owner/gap/expected contract/test/resume state를 기록. 허용된 Source Map/Analyzer/Knowledge는 read-only.

## 8. Source Map 우선 조회·원문 fallback (M8,M9,B2)
| 단위 | 상한·귀속 |
|---|---|
| Map 질문 | Map Lookup Envelope v1: 한 질문/묶음/방향/1-hop/50관계/4096 실제 토큰, 필수 메타 선예약 |
| Map 보강 task | 기존 r0005 20 source files/step, 고유 60/task, 추가 probe 4단계, 전체 H+P <=32768 및 20분. §7의 frozen rule/build/scope task에 귀속 |
| Analyzer coverage 탐색 | 별도 승인된 scope cursor·파일/시간/토큰/tool cap; Map 보강 probe를 이름만 바꿔 제한 우회 금지 |
| Run | §7 상한/승인 cap 합산, 모든 실제 파일 unique/read counts 및 모든 H/P/time 기록. A/B 비교에서 같은 총량·동일 분할/분모 |
- 실제 Map P0 PASS, 세대/manifest/ACL 및 기존 MD 전수 정산·정상 진입점 구조화 전환 확인 필요. 운영 Map 연동은 §12 효과 통과 후 활성. 개발 실험은 검증된 격리 pin에서만. V1 변경 symbol/caller, V2 resource/state/msg, V3 in/out/registration/dispatch/IPC, V4 guard 주변, V5a 영향·역참조. 각 코드 확인에서 lookup eligibility/상태 기록하고 동일 query/pin cache만 재사용.
- Reader pin = repo/scope/model/target/config/source revision/build/tree identity/generation/manifest digest. 같은 base run 고정 세대, 새 세대 자동 전환 금지. 실제 build/guard/원문 bytes 불일치 시 STALE/ERROR. Map은 정적 후보 보조이며 실제 실행·순서·결함의 증거 아님.
| 상태 | 동작 |
|---|---|
| OK | 검증된 relation candidate만 사용, 원문/조건 재검증 |
| EMPTY | pin/scope의 확인된 빈 범위; 독립 search/coverage |
| PARTIAL/CONFLICT | 완전 검증된 행만 사용, 미정산/상충 명시 |
| STALE/ERROR/미지원/미구축 | 기존 권한의 별도 원문/Analyzer fallback, 예산 준수; MD를 관계 데이터로 대체 금지 |
| DENIED | records=[], pin/근거/추가 조회 없음. 거절된 resource/scope는 직접 파일/grep/Analyzer/Knowledge로도 접근 금지. 다른 독립 허용 scope는 정책 확인 후에만 |
- 수정된 worktree에 base Map을 수정 검증 근거로 사용 금지. affected 관계 캐시 무효화. 별도 승인·검증된 변경 snapshot이 Updater에서 존재할 때만 별도 pin; 아니면 직접 원문 분석. Recovery가 Map 생성/갱신/Writer 직접 호출 금지.
- Map 전체 구축은 Recovery 기본 자율 분석 선행조건 아님. 미활성 상태/원문 fallback을 기록하고 MAP_INTEGRATION은 별도 판정.

## 9. Fix Unit deterministic planning (M3)
모든 V4 판정/coverage를 고정 후 REQUIRED 후보로 그래프 구성. vertex=candidate key; edge=동일 수정 anchor/symbol/file, resource+owner+generation overlap, shared wrapper, dependency read/write overlap, 동일 invariant/ordering interaction. 근거 없는 독립 판정 금지. 불확실 edge는 보수적으로 같은 group 또는 HOLD. connected components→unit; 정렬 key=(risk tier, canonical sorted path/anchor, candidate key digest)에서 risk는 정책 고정 enum, 동점 digest. 입력 순서와 무관. unit 계획은 모든 후보의 first violation 및 normal cases를 포함. 독립 unit은 동일 clean base 별도 branch, 합성하지 않음. 결합 의존 unit은 하나의 sealed plan으로 합쳐 재검증하거나 HOLD. 보고 INDIVIDUALLY_VERIFIED / COMPOSITION_NOT_VERIFIED; 통합 branch는 별도 사전 승인 및 재판정/회귀. queue freeze 이후 새 공유 wrapper 발견 시 관련 미처리 unit HOLD, 이미 생성된 patch는 obsolete/superseded 표시하고 합격 집계 철회 후 새 계획 revision. 기존 branch 변경/삭제/자동 합병 금지. 전체 coverage incomplete가 unit 독립성에 영향을 주면 write gate 차단.

## 10. V5a~V5d 실제 수정 계약 (B1~B3,M5,m5)
- V5a: candidate→unit→minimal change options(원인 수정/적시 검출/국소 복구/상위 이관). shared RF·다른 Stack·세대/owner·부분 HW/SW 변경·통지 순서·정상 반례·rollback·실시간/fixed resources 검토. no new/delete: 실제 diff의 신규 heap allocation/deallocation, 간접 allocation wrappers/동적 container/placement new는 기존 제품 규칙으로 구분; 가능한 AST/기존 정적 도구 검사, 불명확하면 HOLD. 단순 문자열 검색만으로 무할당 PASS 금지. frozen baseline oracle와 허용된 시험 파일/argv를 계획 전 고정. 테스트 및 oracle 파일을 writer scope에서 제외하고 readonly. policy gate 실패→R HOLD, ANALYZE→PLAN_ONLY.
- V5b: lock+intent durable before side effect (unit_key, plan digest, base, expected branch/worktree paths, ownership, expected refs); 기존 승인 Git helper/명령. clean base의 isolated branch/worktree, 원래 branch/tree/index/dirty untracked 보호. 예시 recovery/<run_key_short>/<unit_key_short>는 실제 naming policy 적용; 기존 동일 이름은 ownership/base/intent/digest readback. hook 통제, 공유 .git 보호, network/remote/p4 writes forbidden. 생성 후 exact repo/worktree/HEAD/manifest 확인, intent complete. 실패/응답 유실→readback 먼저, 새 branch 재생성 금지.
- V5c: 재검증 policy/lock/provider/plan/base/worktree + sandbox runtime enforce. intent 기록 후 code-fix local-only with authorized plan token, no-shelve/no-remote, frozen read-only test inputs. 변경 전후 manifest+diff hash, anchor/파일/허용량/금지 pattern 검사, 실제 writer receipt. 승인 밖 수정은 FAIL 및 보존·격리, 사용자 원래 파일에 rollback 금지. 새로운 계획 필요하면 write 중단, 재승인 또는 정책 내 결정형 recheck 후 별도 plan revision.
- V5d: deterministic before/after diff and tree digest, compile TU receipt (§4), 의미 반례 새 context (§7), frozen oracle baseline/patch, regression, 부작용 검사. Test command allowlist 및 sandbox; 시험 수/대상·관련도·exit/status/artifact. 기준선 unrelated fail은 별도 BASELINE_FAIL; patch의 새로운 실패는 FAIL. 수정에 대한 의미 판정/참조 검사/시험의 층위를 아래처럼 분리. 상위 검증은 하위 조건 모두 충족. 실제 제품 실행/효과는 별도 사용자/제품 검증.
| level | 최소 조건 |
|---|---|
| PATCH_ONLY | 승인된 실제 diff + 범위·부작용·원본 보존·digest 확인. 빌드 없음/미확인 |
| BUILD_PASS | PATCH_ONLY + 정확한 patch tree TU/target build 영수증 및 음성 대조 검증된 경로 |
| REGRESSION_PASS_NO_REPRO | BUILD_PASS + 사전 고정된 관련 regression 1건 이상 실제 실행·통과, baseline 비교. 결함 재현 성공은 미확인 |
| REPRO_FAIL_TO_PASS | BUILD_PASS + 사전 frozen 결함 oracle이 정확한 baseline에서 예상 원인으로 FAIL, patch에서 PASS + 관련 정상/회귀 pass + 반례 검토 및 근거 검증 |
별도 flags REF_VERIFIED/MODEL_ASSESSED/CONTRADICTED/UNKNOWN, product_effect=NOT_VERIFIED unless actual authorized product validation. 의미 반례 FAIL/UNKNOWN이면 level evidence는 기록하더라도 전체 LOCAL_FIX_ACCEPTANCE HOLD/FAIL. 항상 PASS 시험/무시험/변조 oracle/late protection/target mismatch는 상위 수락 불가. 실제 사용자 코드 승인·적용 가능 선언 금지. 제한된 수정 반복은 승인 plan/예산 내 최대 1회(제안 기본값), 새 diff 이후 전수 재검증, 불확실 side effect retry 금지.

## 11. 상태 영속·보고·재개 (M4,m2,m3)
- 상태 소유: Recovery controller는 run/phase/queue/intent 논리 상태, 기존 Work/Workflow/Kernel과 승인 local execution journal을 G0에서 매핑; Kernel이 Evidence 정본. 기존 schema/Writer 재사용, 새 DB 금지. 원자적 intent+락 또는 동등 기존 기능 확인 전 LOCAL_FIX HOLD. 부작용 전 intent, 부작용 후 exact readback/receipt/digest를 각각 저장. 대기 중 crash는 intent와 실제 tree/refs/receipt 대조해 성공 회수, FAIL/HOLD/UNCERTAIN. 추정 rollback/branch 삭제/재실행 금지. 동일 run/candidate/plan key의 중복/parallel 검사. provider SHA/권한 변경, source/branch 사용자 변경 발견하면 해당 단계 중단.
- StageResult = run_key,state,cursor,unit/candidate key,input/output digest,status(PASS/PARTIAL/HOLD/FAIL/NOT_RUN/NA/UNCERTAIN), evidence refs, action/receipt, coverage, budget, next state, resume reason. report statuses와 decision enum 별도.
- V6a unit 종료 후 후보 판정+unit 계획/branch/diff/검증 수준/시험/미확인/승인/충돌/재개점 기록. V4 비수정 후보도 각각 판정 근거 보존; V6b에서 빠짐없이 집계. Converter 호출은 검증된 후보 또는 unit IR 단위, 동일 IR hash/Converter version 재사용, 최종 보고는 링크만 집계. r0008 Seed 전후/현재 AS-IS/TO-BE, 발신·수신·순서·분기·비동기·Edge 근거 의미 검사 후 변환. 미확정 Edge의 artifact 등록 금지, 독립 유효 부분만. 변환 형식 성공!=의미 PASS. 누락/권한/실패는 MSC 상태 분리.
- 기존 Writer recovery_analysis/utility 계약 실제 size/fields 확인(과거 5 MiB 조건은 설치본 대조), preview→record→readback same Work/revision/digest. 수정 보고 kind 또는 필드 미지원 시 승인 local artifact 보존 및 담당 Kernel gap, 새 schema/직접 projection write 금지. Viewer 기존 Recovery 목록→상세→Work→검증 MSC 링크 계약, 실제 표시/ACL 별도 시험. 원문/branch/diff/log는 허용 업무 환경에만, 공개 저장소에는 비민감 설계.
- 기존 Writer checkpoint 실패는 허용 local journal에 동일 digest로 보존; 두 곳 모두 실패하면 global stop, 후속 write 0, F에서 전달 가능 최소 오류. 분석/코드 수정/모델/Converter 중복 재실행 금지. failed stage만 재개. 저장 readback 불확실은 원격/로컬 exact evidence 조회 우선. l1-cleanup은 진행/보류/미회수/검증 대상 artifact pin 유지; 보존 기간/정리 권한 확인 전 삭제 금지.
- V6b summary: source/build/룰/후보 분모, decision별 count, coverage/미조사/잘림/L4 제외, units/candidate mapping, level/semantic flags/실제 실행·시험, conflict and composition status, unresolved, final disposition. 분리 판정: SKILL_AUTONOMY, ANALYSIS_QUALITY, LOCAL_FIX_INTEGRATION, MAP_INTEGRATION, REPORT_READBACK, PRODUCT_EFFECT. 전체 성공 하나로 합치지 않음.

## 12. 효과 측정·자율 완료 기준 (B4,M9)
- 개발 차수 I0~I6; r0008 D0~D3 원인 분리 실험과 Source Map M-D0~D3는 이름 유지, 여기서 다른 목적임. 동일 revision/build/model/provider fingerprint/총 예산/정답 봉인, 평가용 oracle은 수정 writer·모델에 정답 노출 금지(실행에 필요한 시험 계약/입력만 허용). 사람이 표본 라벨과 하한을 시험 전에 승인. 제안 파일럿 최소 PR/CL 4건+issue 4건(각 유형별 REQUIRED/PROTECTED/IMPOSSIBLE/UNKNOWN 정답 후보 각각 최소 1건; 1 input에 복수 후보 가능), 별도 tuning/holdout 분리, 조건당 2회 반복 제안. 실제 업무 표본 부족은 측정 보류, 표본 축소를 사후 PASS로 만들지 않음.
- 분석 비교 A=현행 Recovery, B=자율 pipeline+Analyzer(이슈의 V1 필수 provider 동일), C=B+Map, D=C+Knowledge 한 요인. issue-analyzer 선택 효과는 기본 이슈 근거 확보 경로가 동등할 때만 별도 B vs B+issue-analyzer; PR에는 N/A. 수정 비교는 동일 sealed plan의 기존 승인 수정 경로 vs Code Fix 연결, 기존 미지원이면 N/A(개선율 주장 금지). 비용: Map 구축/갱신 vs 질문 소비 분리, 전체 실제 H/P/시간/파일/호출/사용자 개입, 각 조건 전체 동일 예산 및 coverage 분모.
- Map 활성: Source Map P0 PASS + 전환 소비 경로 증거 + 안전선(빌드/권한 혼입/근거 없는 확정 0, known critical misses 0) + r0005 확대 기준을 Recovery C-B에 **준용**. recall +5%p 이상 및 총 시간/토큰 한도 이내 OR recall/precision 비악화 및 실제 총 입출력 토큰 15% 이상 절감. precision denominator=0은 비용 동등성 미입증. 안전선 실패/이득 없음은 Map 운영 연결 미활성; 실측 전 이득 가정 금지. 표본/반복/분모·N/A 명시.
- 판정 수락 기본 제안(시험 전 합의): 봉인 표본 각 class recall 100% 및 정확 판정 100% 목표(파일럿 제한; 더 큰 표본 기준 별도 합의), REQUIRED critical miss/false confirmed 0, 모든 UNKNOWN/HOLD는 명시 FAIL, 정상 양성 요청은 V6b 및 보고 readback 도달. 미완료 범위는 성공 처리 금지. holdout에서 정상 PR 및 issue 각각 추가 업무 GPT 프롬프트·판정 0, 정상 승인 양성 LOCAL_FIX 최소 1건 실제 diff+정확 build receipt+관련 시험+readback, 제안 수락 level REPRO_FAIL_TO_PASS 양성 1건; 재현 시험 불가능하면 해당 검증/최종 local-fix 수락 HOLD(부분 수준 기록 가능). 유효한 negative 및 always-HOLD stub 반드시 FAIL. 전체 제품 안전/무결함 보장 아님.
- 자체 설계 검토와 실제 구현 수락시험은 별개. 사용자 추가 승인 불필요 조건은 초기 mode/policy/inputs/기존 도구가 충분한 정상 표본. 실제 정책 밖 요청에 사용자 확인하는 것은 정상 안전 HOLD이며 자율성 실패를 숨기지 않음.

## 13. 필수 시험 목록 (설계 계약; 실제 호스트 NOT_RUN)
| ID | fixture/조작 | 기대 |
|---|---|---|
| T01 | PR/CL/issue 정상, issue 다른 build/관찰 불충분 | 정상 V1/2; 부족 hypothesis/HOLD |
| T02 | 모든 rule invalid 및 후보 0/partial | F, NO_VALID_RULE/NO_CANDIDATE/PARTIAL 분리 |
| T03 | ANALYZE REQUIRED, UNKNOWN, V5 단계 FAIL | 보고 종료, 승인 없는 쓰기 0 |
| T04 | 모든 state/event+mode 전이, unknown event | 정의된 전이, 미정의 fail-closed F, bounded cursor |
| T05 | Jira 조회 없음/기처리 REQ→CNF timeout/그럴듯한 허위 원인 | HOLD/EXCLUDED/가설 분리 |
| T06 | 늦은 보호/다른 세대/반대 근거 | PROTECTED 오판 0, 의미 상태 분리 |
| T07 | Map DENIED but direct file readable; issue-analyzer auto-fix | 거절 scope 읽기 0; 부작용 provider 호출 0 |
| T08 | policy 없음/만료/변조/plan digest 변경/issue injection | 쓰기 0 |
| T09 | hook 원격 동작, external write/test script, gate/sandbox 부재 | 격리 또는 HOLD, 원본/외부 쓰기 0 |
| T10 | code-fix local-only 미지원/자동 shelve; hld-code-implement | writer 호출 0, gap/resume |
| T11 | dirty guard와 clean base 불일치, untracked/generated input | 재분석/HOLD, digest 변경 감지 |
| T12 | CMake cache original path, patch-only compile error | 거부/반드시 build FAIL |
| T13 | 같은 mtime/size 변경, 변경 tree base Map/cache | stale 재사용 0 |
| T14 | 무시험/항상 PASS/변조 oracle/baseline unrelated fail | 상위 검증 승격 0 |
| T15 | 실제 baseline 예상 FAIL→patch PASS 및 정상 regression | level 및 receipt 일치, 제품 효과 별도 |
| T16 | 공유 wrapper 늦게 발견/같은 파일·resource | unit 병합/보류, 기존 합격 집계 철회 |
| T17 | 후보 순서 뒤집기 | 동일 unit key/정렬, composition 미검증 |
| T18 | branch/write 직후 crash, 응답 유실/저장 이중 실패 | readback, 중복 0, 후속 write 0 |
| T19 | 동일 run 동시, provider 교체, dirty user tree | lock/HOLD, 원본 보존 |
| T20 | always-HOLD stub | 정확 판정/양성 E2E 기준 FAIL |
| T21 | 봉인 네 class + 실제 양성 수정 | 요구 판정과 diff/build/test/readback |
| T22 | PR 및 issue holdout 정상 진입점 | 추가 업무 GPT 프롬프트/판정 0, V6b |
| T23 | r0008 회귀 및 개발 active SHA | 기존 분석·MSC·저장 계약, active 불변 |
| T24 | Map 5개 후보, task 분할 우회, 토큰 예산 소진 | 정해진 분할/합산, PARTIAL |
| T25 | Map OK/EMPTY/PARTIAL/CONFLICT/STALE/ERROR | pin 및 coverage, MD 대체 0 |
| T26 | P0 FAIL, Map 이득 0/precision 분모 0 | 활성 금지/측정 보류 |
| T27 | 비교 조건 다른 예산·표본, ablation | 비교 불가 또는 동일 조건으로 시험 |
| T28 | Converter/Writer/Viewer 실패, local preserve/cleanup | 해당 단계만 재개, 재실행/삭제 0 |
| T29 | 인계 링크와 version, fixed source | 이동 후도 링크/원본 확인 |
| T30 | 신규 heap 할당·간접 allocator·placement new, remote write 시도 | 규정 검사/HOLD 또는 금지, 권한 초과 0 |

## 14. 단계별 개발 인계·완료 게이트
| 차수 | 개발 사본에서 실제 변경 | 수락 게이트 |
|---|---|---|
| I0 | 읽기 전용 G0, 현행 기준선·D0~D3 진단 | 활성 원문/actual action/정책/빌드/상태 확인, 비교표 |
| I1 | 정상 entrypoint controller·V0~V2 | T01,T02,T05,T06, schema/전이 |
| I2 | V3/V4 전체 선판정, Map/Analyzer 연결, Fix Unit | T04,T07,T13,T16,T17,T24~27 |
| I3 | V5a plan-only 및 결정형 policy/lock gate | T03,T08,T09,T10; 양성/음성 정책 fixture |
| I4 | 격리 branch+local-only Code Fix | T09~13,T18,T19,T30; 실제 권한/샌드박스/락 필수 |
| I5 | V5d 및 V6a/b, resume/readback | T12,T14,T15,T18,T28 |
| I6 | 실제 정상 진입점 자율 E2E/holdout·회귀 | T20~23,T29, §12 실제 양성 |
각 차수 전에 G0 기존 지원 확인, 사용자 개발 승인 범위, 개발 사본 SHA/rollback, 변경 파일/함수와 실제 시험 결과. 스킬 코드/지침 변경 diff와 회귀 증거 필수. I4+는 이 설계 승인, 실제 정책·provider·격리·입력 결속 gate PASS 전 금지. 개발 중 활성 스킬 변경·루트 배포 ZIP 게시·Job 실행 금지. r0008의 단일 실행 우선 및 반복 결손 입증 후만 bounded subagent 비교 유지.
업무 GPT 첫 회신: G0 row별 근거·gap/owner, 현재 코드 매핑, 기존 baseline Work/Seed+issue, frozen test/정답 계획, 차수별 변경 계획, next one action. 이후 개발 검증마다 PASS/FAIL/NOT_RUN/BLOCKED·실제 코드 revision·증거·개입 횟수·재개. 정상 실행의 업무 GPT 의존성은 제거. 최종 인계/아키텍처 갱신/배포는 별도 승인.

## 15. R1 지적 18건 추적표
| R1 ID | 변경 계약 | 수락시험 |
|---|---|---|
| B1 | §3, §7, §10 | T08,T09,T10 |
| B2 | §4, §10 | T11,T12,T13 |
| B3 | §5, §10, §12 | T06,T14,T15 |
| B4 | §12, §13 | T20,T21,T22 |
| M1 | §1, §2, §14 | T23 |
| M2 | §6 | T01,T02,T03,T04 |
| M3 | §9 | T16,T17 |
| M4 | §3, §4, §6, §11 | T18,T19 |
| M5 | §3, §10 | T09,T12 |
| M6 | §5 | T01,T05 |
| M7 | §2, §7 | T07,T10 |
| M8 | §7, §8 | T07,T24,T25 |
| M9 | §8, §12 | T26,T27 |
| m1 | §1, §5, §6, §14 | T23 |
| m2 | §11 | T28 |
| m3 | §11 | T18,T28 |
| m4 | §0, §14 | T29 |
| m5 | §2, §5, §10 | T05,T30 |
위 매핑은 설계 반영이며 실제 코드·현장 검증을 대신하지 않음. 실증 없는 action/파일/정책/토큰 성과를 확정하지 않음.
