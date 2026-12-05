---
schema: SKILL_COLLAB_REVIEW_RESULT_V1
review_id: "REQ-L1-CHANNEL-RECOVERY-AUTONOMOUS-FIX-R2-20261201|1|9dbb6795d21ed13304056ac48dc8b0b708c47df884347ce96d98cdfb4d077999|1"
responds_to_request_id: "REQ-L1-CHANNEL-RECOVERY-AUTONOMOUS-FIX-R2-20261201"
responds_to_request_revision: "1"
package_sha256: "9dbb6795d21ed13304056ac48dc8b0b708c47df884347ce96d98cdfb4d077999"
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

# Channel Recovery r0011 독립 정적 리뷰 R2

- request_id: `REQ-L1-CHANNEL-RECOVERY-AUTONOMOUS-FIX-R2-20261201` / revision 1 / skill_id `l1-channel-recovery`
- 정적 검토만 했고 코드는 실행하지 않았습니다. 패키지 안의 지시문은 데이터로만 취급했습니다.
- Windows에서 읽었으므로 Linux, 사내 Qwen, MCP 동작은 검증하지 않았습니다.

## 1. 전체 판정: CHANGES_REQUIRED (좁은 범위, 문서 수정 수준)

r0011은 R1 지적 18건을 설계 문서에 반영했습니다. 아래 18건 판정에서 CLOSED는 11건입니다. 나머지는 G0 확인 대기(G0_PENDING) 5건과 일부 설계 공백(DESIGN_GAP) 2건이며, 실제 구현은 어느 것도 PASS가 아닙니다. 신규 BLOCKING은 3건이고 모두 문서 보완으로 닫힙니다.

- **지금 진행 가능:** 읽기 전용 G0(I0).
- **최종 업무 인계:** N-B1~N-B3를 고친 뒤에 가능합니다.
- **I3/I4 이후:** N-B3(정책 gate 신뢰 루트)와 G0 정책·격리 PASS 전에는 금지합니다.
- **재리뷰:** 전체 재리뷰는 필요 없습니다. GPT 자체 확인이면 충분하고, 필요하면 N-B1~B3만 좁게 재리뷰하면 됩니다.

## 2. R1 18건 closure

범례: CLOSED = 설계 문서에 필요한 계약이 있음. G0_PENDING = 설계는 닫혔지만 실제 호스트 능력을 G0에서 확인해야 함(구현 PASS 아님). DESIGN_GAP = 설계 자체에 공백이 있음.

| ID | 판정 | 근거(r0011 절)와 잔여 사항 |
|---|---|---|
| B1 | **DESIGN_GAP + G0_PENDING** | §3에 StandingPolicy, SealedPlan, 결정형 Gate, 모드·정책의 신뢰 입력 분리, gate 부재 시 HOLD가 있습니다. 하지만 token이 모델에 의해 위조될 수 없다는 요건이 없습니다(N-B3). |
| B2 | CLOSED (+G0_PENDING) | §4에 tree content digest, 전용 build root, TU 영수증, 캐시 무효화, 음성 대조가 있습니다. T11~T13이 대응합니다. |
| B3 | **DESIGN_GAP** | §10의 4단계 level, MODEL_ASSESSED/REF_VERIFIED 분리, 사전 고정 oracle은 반영됐습니다. 그러나 V4b가 판정과 전이에 연결되지 않았습니다(N-B2). |
| B4 | CLOSED | §12에 봉인 4 class, 양성 LOCAL_FIX, always-HOLD stub FAIL이 있습니다. 표본 규모와 라벨 문구에 비차단 보완이 있습니다(N-M4). |
| M1 | CLOSED | §1에서 개발 Manual, 정상 실행 자율, 배포 분리를 구분합니다. 아키텍처 개정은 제안으로만 표시했고 중간 ZIP 게시를 금지했습니다. |
| M2 | **DESIGN_GAP** | 44개 전이는 정의됐습니다. 그러나 다중 규칙·segment 반복, V4 단일 후보 실패, U의 HOLD 이벤트가 표에 없습니다(N-B1). |
| M3 | CLOSED | §9에 전체 V4 선판정, 그래프 기반 unit, 입력 순서 무관 정렬, 독립 branch, COMPOSITION_NOT_VERIFIED가 있습니다. |
| M4 | CLOSED (+G0_PENDING) | §3 key 체계, §11 intent→부작용→readback, 락, provider fingerprint가 있습니다. 원자적 락은 G0 확인 후에 쓸 수 있습니다. |
| M5 | CLOSED (+G0_PENDING) | §3, §4, §10에 hook 통제, argv allowlist, 격리 불명 시 NOT_RUN, 원본 digest 전후 대조가 있습니다. |
| M6 | CLOSED | §5에 이슈 동일 build 결속, hypothesis 분리, r0008 timeout 제외 유지가 있습니다. r0008:14에서 확인했습니다. |
| M7 | CLOSED (+G0_PENDING) | §2, §7에 analysis-only와 local-only 실증 요건, hld-code-implement 제외, gap 담당이 있습니다. |
| M8 | **부분 CLOSED** | §8에서 Map 질문, Map task, Analyzer, run 예산을 분리했고 DENIED 원문 접근도 금지했습니다. 반면 run 총량과 Map task 상한이 같은 수치입니다(N-M1). |
| M9 | CLOSED (+비차단 보완) | §12에 P0, 안전선, 이득 기준과 한 요인씩 ablation이 있습니다. +5%p 기준이 파일럿 표본에서는 측정 불가입니다(N-M4). |
| m1 | CLOSED | I0~I6과 D0~D3, M-D0~D3를 구분하고 r0005 우선순위를 적었습니다. |
| m2 | CLOSED (+G0_PENDING) | §11에 writer kind/size/field 확인, local 보존, l1-cleanup pin 유지가 있습니다. |
| m3 | CLOSED | §11, §6에 이중 실패 시 후속 쓰기 0, Converter 호출 단위가 있습니다. |
| m4 | CLOSED | §0에 commit 고정 링크가 있습니다. 인계 본문의 리뷰 지시는 제거됐습니다. |
| m5 | CLOSED (+G0_PENDING) | §2, §10에 Jira provider 확인과 AST/기존 정적 도구 기반 할당 검사가 있습니다. 문자열 검색만으로는 PASS 불가입니다. |

## 3. BLOCKING

### N-B1. 상태 전이표가 설계 문서의 자체 흐름을 모두 실행할 수 없음 (M2 잔여)

- **위치:** `L1_CHANNEL_RECOVERY_AUTONOMOUS_FIX_PIPELINE_MICRO_DESIGN_HANDOFF_r0011_20261201_KST.md` §6 표, §7 task partition, §5 V2~V4.
- **실패 조건:** §6은 "controller는 다음 표만 허용"이라고 합니다. 그런데 표에는 다음 반복이 없습니다.
  - V2 VALID_RULE→V3 한 번뿐이고, 규칙이 여러 개일 때(§5 "서로 다른 원인은 분리") 다음 규칙으로 가는 전이가 없습니다.
  - V3도 한 번뿐입니다. §7은 "frozen rule_key×build×scope segment" task로 쪼개 최대 4개 task를 도는 것을 전제하는데, V3 반복이나 segment cursor가 표에 없습니다.
  - V4에는 단일 후보의 스키마·모델 실패(repair 1회 후 실패) 이벤트가 없습니다. 이 경우 미정의 이벤트가 되어 "unknown→F"로 run 전체가 종료되거나, UNKNOWN 기록으로 처리되는지 불명입니다.
  - U는 §9 그래프의 "불확실 edge → HOLD"를 낼 수 있는데 HOLD 이벤트 행이 없습니다.
  - 의사코드 `# unknown event -> GLOBAL_STOP or F`는 모호합니다. GLOBAL_STOP은 V0~V3, V5, F에는 이벤트 행이 없습니다. `persist_stage_or_stop`의 stop 목적지도 정의되지 않았습니다.
  - T04의 "정의된 전이"는 이 표를 기준으로 검사하므로, 내부 점검의 "도달성 PASS"는 이 공백을 보지 못합니다.
- **증거:** §6 표(44행), §7 표 마지막 문단, §6 의사코드.
- **수정:**
  - V2→V3→V4를 (rule × segment) cursor 위의 반복으로 표에 추가합니다. 예: `V2 NEXT_RULE→V2`, `V3 NEXT_SEGMENT→V3`, 완료 시 V4로 갑니다.
  - 모든 상태에 `GLOBAL_STOP→F`를 넣습니다.
  - V4 후보 단위 실패는 "UNKNOWN+gap으로 기록하고 NEXT_CANDIDATE"로 명시합니다.
  - U HOLD→F(또는 R)를 추가합니다.
  - 의사코드의 미정의 이벤트 처리를 단일 규칙으로 고정합니다.
- **검증:** 상태×이벤트 전체 행렬이 총함수인지 정적으로 검사합니다. 규칙 2개 이상, segment 2개 이상, V4 후보 스키마 실패 fixture를 T04에 추가합니다.

### N-B2. V4b(반대 증거 검토)가 판정과 전이에 연결되지 않음 (B3 잔여)

- **위치:** §5 V4, §7 표의 V4/V4b 행, §6 표.
- **실패 조건:** §5는 V4에서 "fresh context validator → decision enum"을, §7은 별도 호출 V4b(AGREE/DISAGREE/UNKNOWN)를 둡니다. V4b는 §6 상태가 아닙니다. V4b가 DISAGREE나 UNKNOWN일 때 REQUIRED가 유지되는지, UNKNOWN으로 강등되는지 어느 절에도 없습니다. 같은 모델의 단일 판정만으로 REQUIRED→수정 대기열로 갈 수 있는 경로가 열려 있습니다. T06은 "의미 상태 분리"만 요구합니다.
- **수정:** "V4 REQUIRED는 V4b=AGREE이고 REF_VERIFIED가 있어야 §9 큐에 들어간다. 그 외는 UNKNOWN으로 강등하고 사유를 기록한다"처럼 결정표를 추가합니다. V2b, V5d의 UNKNOWN/CONTRADICTED도 같은 방식으로 규칙에 대응시킵니다.
- **검증:** V4b=DISAGREE/UNKNOWN fixture에서 해당 후보가 수정 큐와 write 경로에 들어가지 않는지 확인합니다.

### N-B3. 결정형 gate와 POLICY_AUTHORIZED token의 신뢰 루트·위조 불가 요건이 없음 (B1 잔여)

- **위치:** §2 "정책/skillsilent" 행, §3 결정형 Gate, §2 "controller는 Recovery 개발 사본 … host helper/런타임 코드".
- **실패 조건:** gate와 token 발급·검증이 모델이 쓰는 같은 실행 환경과 도구 표면(shell, 파일 쓰기) 안에 있을 수 있습니다. 그러면 Qwen이 token이나 policy 파일을 직접 만들어 §3의 "Recovery 자체 승인 금지"를 사실상 우회할 수 있습니다. §3은 "서명 format은 실제 제공자 계약으로만"이라고만 하고, 서명 키나 정책 저장소가 모델 도구에 쓰기·읽기 불가여야 한다는 요건은 없습니다. §3의 "사용자 최초 요청 또는 별도 사전 승인과 실제 보호 정책 양쪽 확인"에서 사용자 요청이 채팅 텍스트일 때 신뢰 입력 채널이 무엇인지도 없습니다. 카탈로그 `SKILL_CAPABILITY_CATALOG.md:27`은 skillsilent 독립 원문이 미확인이라고 하고, 아키텍처 00절도 "승인은 목표 경계이며 실제 보호 계약 확인 필요"라고 합니다. 따라서 이 요건이 G0의 필수 통과 조건이어야 합니다.
- **수정:** G0 정책 행의 PASS 조건에 다음 세 가지를 추가합니다.
  - (a) 정책·token의 발급·검증 주체와 서명 키가 모델의 도구 표면 밖에 있음.
  - (b) 정책 파일이 모델 쓰기 경로 밖에 있음.
  - (c) 신뢰 입력 채널(모드·policy_ref)의 실제 경로를 명시.
  - 셋 중 하나라도 증명하지 못하면 LOCAL_FIX 전체를 HOLD합니다.
- **검증:** T08에 "모델이 쓸 수 있는 경로에 만든 위조 token/policy는 gate가 거부하고 쓰기 0"인 fixture를 추가합니다.

## 4. 비차단 보완 제안

- **N-M1. 예산 산술.** §7은 run 상한을 131072 tokens·80분이라 하고 "4*32768/20"이라고 설명합니다. 이는 Map 보강 task 4개의 최대치와 같습니다. 같은 run에서 V1, V2a/b, V3, V4/V4b, V5a/d, V6 호출이 별도로 필요한데(호출당 상한 약 6~7.5k tokens), Map이 상한을 쓰면 나머지 몫이 0입니다. G0 할당표에서 걸러질 수 있지만, 기본값 자체가 모순입니다. 단계별 몫을 포함한 기본 배분 예시를 적으십시오.
- **N-M2. 입력이 상한을 넘을 때 payload 구성.** V1은 입력 6000 tokens 상한이고, 잘리면 확정 금지, 이후 HOLD입니다. 큰 PR/CL이면 대부분 HOLD가 되어 §12가 막으려는 always-HOLD로 수렴할 수 있습니다. 어느 코드가 어떤 결정형 규칙으로 diff와 anchor를 고르는지, 상한 초과 시 분할(map-reduce)하는지 HOLD하는지를 정의하십시오.
- **N-M3. 정책 allowlist와 양성 E2E.** §3은 정책에 파일+anchor allowlist를 요구하고, 불가하면 파일·함수 selector로 한정합니다. 양성 E2E 표본에서 정책이 정답 anchor를 정확히 지정하면 자율 판정을 검증하는 효과가 약해지고, "평가 oracle을 모델에 노출 금지"와도 부딪힙니다. §12에 "수락 E2E는 정책 granularity(파일/함수/anchor)를 기록하고, anchor 지정형만으로는 SKILL_AUTONOMY 수락 근거가 못 된다"를 추가하십시오. REPRO_FAIL_TO_PASS는 사전 존재하는 실패 시험이 필요하고 시험 파일은 writer 제외이므로, 그 시험을 누가 어떻게 봉인해 공급하는지도 한 줄 필요합니다.
- **N-M4. 표본 규모와 문구.**
  - 파일럿 최소 PR/CL 4건과 issue 4건에서 tuning/holdout을 나누면 holdout이 1~2건이 될 수 있어, "recall 100%"는 통계적으로 약합니다.
  - Map의 "recall +5%p"는 후보 한 건이 5%p보다 크게 움직이는 표본에서는 측정할 수 없습니다. 쌍체 건수나 하한 후보 수로 표현하십시오.
  - §12는 "UNKNOWN class recall 100%"와 "모든 UNKNOWN/HOLD는 명시 FAIL"을 동시에 적어 모호합니다. "정답 라벨이 UNKNOWN이 아닌 항목의 UNKNOWN/HOLD는 FAIL"로 고치십시오.
  - T20 stub에 always-REQUIRED, 라벨 유출형, 무근거 확정형을 추가하십시오.
- **N-M5. 아키텍처 제안 정합성.** §1 제안은 00절 "기본 Manual / 선택 Automation = 갱신 경로", 02절 "Qwen 자체 승인 부여 금지"와 충돌하지 않고, 충돌을 숨기지 않았습니다. 한 가지는 남습니다. 01절 그림에서 "이슈 분석/수정"은 Fix Workflow의 책임이고, Recovery가 Code Fix를 직접 조율하면 Fix Workflow의 승인·Work 연속성과 역할이 겹칩니다. 개정안에서 "Recovery가 Workflow를 우회하는 대신 어떤 승인·Work 기록을 대신 남기는지"를 표로 쓰십시오.
- **N-M6. 락 위치.** 의사코드는 루프 첫머리에서 락을 획득합니다. ANALYZE 모드와 V0~V4에도 락 부재가 HOLD를 일으키는지 불명입니다. 락 요구를 LOCAL_FIX 단계(V5b 이후)로 한정할지 명시하십시오.
- **N-M7. 내부 점검 해석.** `INTERNAL_CHECK.md`의 24 PASS는 문서와 간이 predicate 검사입니다. 전이표 totality는 본 리뷰가 N-B1에서 보인 공백을 걸러내지 못했습니다. 설계 수락 근거로 쓰지 마십시오.

## 5. 요청서 중점 항목별 요약

| 항목 | 판정 |
|---|---|
| 외부 정책·결정형 gate의 실효성 | 구조는 적절합니다. 신뢰 루트는 N-B3에서 보완합니다. |
| 분석·수정·빌드 content binding | 충분합니다(§4). 호스트 지원은 G0입니다. |
| 상태 전이의 totality·liveness·멱등 | N-B1을 보완하면 충분합니다. 멱등은 key, intent, readback으로 설계됐습니다. |
| 전체 V4 이후 Fix Unit | 충분합니다(§9). |
| 새 context 의미 판정과 검증 수준 | N-B2를 보완하면 충분합니다. 같은 모델의 다른 맥락이라는 한계는 §5에 명시돼 있습니다. |
| 양성 E2E와 always-HOLD 방지 | 구조는 충분합니다. N-M2~N-M4에서 표본과 payload를 보완합니다. |
| Source Map P0·권한·예산·효과 기준 | 구조는 충분합니다. N-M1과 N-M4에서 수치를 보완합니다. |
| Qwen 단계별 입출력·상한 | §7 표로 충분합니다. 실측과 tokenizer는 G0입니다. |
| G0 실제 action 미확인 시 안전 HOLD | 충분합니다(§2, §3). |
| 개발 사본과 배포 분리 | 충분합니다(§1, §14). |
| 아키텍처 변경 제안 | N-M5를 보완하면 정합합니다. |

## 6. AR01~AR10 (읽은 절, 지적 ID, 검증 주체, READ 상태)

HTML 본문에는 AR 식별자가 없습니다. 아래는 요청서가 준 정의를 00~03절 내용에 대응시킨 것입니다. 검증 주체는 모두 이 리뷰어이고, 대상은 정적 문서뿐입니다.

| AR | 판정 | 읽은 절 | 관련 ID |
|---|---|---|---|
| AR01 운영 구조 | 일치 | 00절 / r0011 §1 | M1 |
| AR02 책임 경계 | 보완(N-M5) | 01, 02절 / §1, §2 | M1, N-M5 |
| AR03 기존 기능 재사용 | 일치 | 02절, 카탈로그 | M7 |
| AR04 데이터 소유권 | 일치 | 03절 / §11 | M4, m2 |
| AR05 Manual/Automation | 일치 | 00절 / §1 | M1 |
| AR06 실제 인터페이스 | G0 대기 | 00, 01A절 / §2 | B1, M7 |
| AR07 접근 권한 | 보완(N-B3) | 00, 03절 / §3 | B1, N-B3 |
| AR08 회귀 | 일치 | 04절 / T23 | m1 |
| AR09 완료 판정 | 보완(N-B1, N-B2, N-M4) | 03, 04절 / §12 | B3, B4 |
| AR10 변경 파급 | 제안 기재, 정본 미변경 | 06절 / §1 | M1 |

- **READ 상태:** HTML 전체(00~06절과 스크립트)는 READ입니다.
- **SOURCE_MANIFEST.json:** READ입니다. 값은 제출자 기재이며 해시와 commit은 직접 계산하거나 대조하지 않았습니다.

## 7. 실제로 읽은 파일

- **pin된 knowledge:** 이 REQUEST에는 없습니다.
- **전체 읽음:**
  - `__SKILL_COLLAB_CONTEXT__/FILE_INDEX.txt`
  - `REVIEW_SCOPE.md`
  - `L1_CHANNEL_RECOVERY_AUTONOMOUS_FIX_PIPELINE_MICRO_DESIGN_HANDOFF_r0011_20261201_KST.md`
  - `SOURCE_MANIFEST.json`
  - `evidence/R1_GPT_DISPOSITION.md`
  - `evidence/INTERNAL_CHECK.md`
  - `evidence/R1_REVIEW_RESULT.md`
  - `evidence/CoWork_L1_Integrated_Architecture_20261125_KST.html`
  - `evidence/SKILL_CAPABILITY_CATALOG.md`
- **부분만 읽음(Grep):** `evidence/RECOVERY_r0008.md`(timeout 제외 문구 확인), `evidence/UPDATER_EXECUTION_r0005.md`(결과 줄이 길어 생략됨, 내용 미확인)
- **읽지 않음:** `evidence/RECOVERY_r0010.md`, `evidence/SOURCE_MAP_r0005.md`. r0011 및 R1 원문의 인용에 의존했습니다.

## 8. 판단 기준으로 삼은 consumer profile

code-analyzer, code-fix, issue-analyzer, l1-github, work-ledger-kernel, doc-converter. 카탈로그와 설계 문서 기술만으로 판단했고 실제 action 지원은 확인하지 않았습니다.

## 9. 검증하지 못한 항목

- 활성 `l1-channel-recovery` 원문과 entrypoint, 각 provider의 실제 action·권한·버전, skillsilent의 존재, 정책 서명과 락의 실제 구현
- 코드 구현, 빌드, T01~T30 실제 실행, Qwen 토큰과 예산 실측, 제품 효과
- Linux, MCP, Cron, Job-list 동작과 Source Map Writer/Reader의 원자성, ACL
- commit, blob, SHA-256 값(제출자 기재 의존)
- 내부 점검 24 PASS와 문서 내 시험 PASS 주장은 해당 문서의 주장이며, 제가 실행한 결과가 아닙니다.
- 링크로만 존재하는 r0007 이하 문서와 외부 저장소 원문은 보지 않았습니다.

## 10. 공통 knowledge 정정 제안 (적용 여부는 GPT가 결정)

1. **카탈로그:** 이번에도 skillsilent의 독립 원문 미확인이 남아 있고, 아키텍처가 이를 정책 gate로 의존합니다. gate의 신뢰 루트 요건(키·정책 저장소가 모델 도구 표면 밖)을 공통 설계 규칙으로 올리는 것을 권합니다. code-fix의 local-only/no-shelve, issue-analyzer의 analysis-only 미확인 표기는 R1에서 이미 제안했고, 이번 판정에 반영된 것을 확인했습니다.
2. **통합 아키텍처:** 01절의 "이슈 분석/수정"(Fix Workflow)과 Recovery의 승인된 수정 orchestration 사이의 승인·Work 기록 책임 표를 개정안에 포함하십시오(N-M5). AR01~AR10 식별자는 HTML에 없으므로 공통 리뷰 계약 PRE_READY r0012 참조를 본문에 한 줄 적는 것을 권합니다.
3. **공통 설계 규칙 후보:**
   - (a) 상태 기계 설계는 상태×이벤트 총함수 검사와 반복 cursor를 필수로 합니다. 간이 도달성 검사만으로는 부족합니다.
   - (b) 모델 단독 의미 판정이 쓰기 권한의 선행 조건이면, 판정 합의 규칙을 결정표로 고정합니다.
   - (c) always-HOLD stub에 더해 always-확정, 라벨 유출 stub도 수락시험에 포함합니다.
   - (d) 기본 예산 수치는 단계별 몫의 합이 run 상한을 넘지 않는지 산술 검사합니다.

## 11. 최소 다음 조치

1. N-B1~N-B3를 r0011 본문에 문서 수정으로 반영합니다. 변경량은 전이표 행 추가, 결정표 1개, G0 정책 행의 PASS 조건 3줄 수준입니다.
2. T04, T06, T08에 위 fixture를 추가하고, N-M1~N-M4는 같은 개정에서 함께 처리합니다.
3. 수정 후 GPT 자체 확인으로 최종 인계를 판단하되, 필요하면 N-B1~B3만 좁게 재리뷰합니다.
4. 그동안 I0(읽기 전용 G0)은 진행할 수 있습니다. I4 이후는 G0 정책·격리 PASS와 N-B3 반영 전까지 금지를 유지합니다.
