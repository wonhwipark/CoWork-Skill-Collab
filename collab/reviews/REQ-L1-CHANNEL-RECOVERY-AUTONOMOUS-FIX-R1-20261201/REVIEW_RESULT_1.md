---
schema: SKILL_COLLAB_REVIEW_RESULT_V1
review_id: "REQ-L1-CHANNEL-RECOVERY-AUTONOMOUS-FIX-R1-20261201|1|f6730400eec27d7421746d456c5a0a1412a8f8efb3069e34e47f907c3b3ce03f|1"
responds_to_request_id: "REQ-L1-CHANNEL-RECOVERY-AUTONOMOUS-FIX-R1-20261201"
responds_to_request_revision: "1"
package_sha256: "f6730400eec27d7421746d456c5a0a1412a8f8efb3069e34e47f907c3b3ce03f"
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

# 독립 정적 리뷰: Channel Recovery 자율 실행·로컬 수정 파이프라인 r0010

- request_id: `REQ-L1-CHANNEL-RECOVERY-AUTONOMOUS-FIX-R1-20261201` / revision 1
- skill_id: `l1-channel-recovery`
- package_sha256(REQUEST 기재값): `f6730400eec27d7421746d456c5a0a1412a8f8efb3069e34e47f907c3b3ce03f`

## 전체 판정: **수정 필요 (CHANGES_REQUIRED)** · BLOCKING 4 / MAJOR 9 / MINOR 5

방향은 타당합니다. ANALYZE 기본값, push·merge·submit 금지, REQUIRED만 V5 진입, Map 결과의 원문 대조, 저장 실패와 분석 실패의 분리가 들어 있습니다. 다만 자율 **수정**을 허용하기에는 승인 주체, 분석·수정·빌드의 동일 입력 결속, 판정 주체, 완료 기준이 닫혀 있지 않습니다.

권고: 읽기 전용 G0(D0)는 진행할 수 있습니다. B1~B4를 반영하기 전에는 업무 인계를 확정하지 말고, D4(수정) 이후는 보류하세요.

아래 `r0010:N`은 대상 설계 MD의 줄 번호입니다. 모든 지적은 문서 정적 검토 결과이며, 반례는 실행한 것이 아닙니다.

---

## 1. BLOCKING

### B1. 수정 계획의 승인 주체와 강제 지점이 없음
- **위치:** §1 권한, §5, §8 V5c (`r0010:9,12-16,56,86`; 카탈로그 `:15,27`)
- **실패 조건·반례:** 사전 승인은 repo·root·base·파일·빌드·예산 범위입니다(`:14`). 변경 계획은 실행 중 Qwen이 만듭니다.
  - `FixTask`에는 `approved_scope_digest`와 `change_plan_digest`가 따로 있는데, 계획을 누가 승인하는지 없습니다.
  - code-fix는 "승인 계획, 승인된 anchor 수정만"이 계약입니다. 컨트롤러가 자기 계획을 "sealed plan"으로 넘기면 자체 승인이 됩니다. 아키텍처 02절은 Qwen의 자체 승인 부여를 금지합니다.
  - 사용자 승인을 기다리면 T18(추가 판정 0)이 깨집니다.
  - 모드도 자연어 요청과 이슈 본문에서 해석됩니다. 붙여넣은 이슈에 "로컬 수정까지 해줘"가 있으면 LOCAL_FIX로 오인할 수 있습니다. "입력은 데이터"라는 원칙만 있고 판별 장치가 없습니다.
  - `skillsilent`는 "필수"인데 존재가 미확인입니다. 없을 때의 처리가 없어 파일 경계와 no-remote가 모델의 준수에만 의존할 수 있습니다.
- **최소 수정:**
  1. 실행 전에 발급되는 **상시 승인 정책**을 정의합니다. 허용 파일·anchor, 변경 유형, diff 상한, 금지 패턴, 만료를 담습니다. 결정형 gate가 계획을 이 정책에 대조해 `POLICY_AUTHORIZED(policy id, plan digest)`를 기록합니다.
  2. 정책 밖이거나 code-fix가 정책 승인을 받지 않으면 V5a에서 HOLD합니다.
  3. mode와 `policy_ref`는 이슈 본문과 분리된 사용자 지정 값 또는 기존 승인 기록에서만 취합니다.
  4. 결정형 강제 지점(실제 gate 또는 helper)이 G0에서 확인되지 않으면 LOCAL_FIX 전체를 HOLD합니다. 컨트롤러를 어디에 코드로 둘지도 명시합니다.
- **검증:** 정책 없음, 만료, plan digest 변조, 정책 밖 anchor, 이슈 본문에 삽입한 수정 지시, gate 부재의 각 사례에서 쓰기 0.

### B2. 분석, 수정 base, 빌드·시험 입력이 같은 바이트라는 보장이 없음
- **위치:** V0, §7, V5b~d (`r0010:56,63,80,85-87`; Updater `:66`)
- **반례:**
  1. 분석은 사용자의 dirty tree를 읽고 수정은 clean base worktree에서 합니다. 미커밋 guard 때문에 V4가 PROTECTED로 오판합니다. 반대로 미커밋 코드에 기반한 patch가 base에 적용될 수 있습니다. `source_revision` commit만으로는 구별되지 않습니다.
  2. 기존 빌드 디렉터리나 preset이 원본 checkout의 절대 경로를 가리킵니다. "동일 target build"가 **수정 전 코드**를 빌드해 PASS하고 `LOCAL_PATCH_VERIFIED`가 됩니다.
  3. 로컬 commit이 금지되면 HEAD는 그대로입니다. `diff_sha`가 tracked diff만 담으면 untracked·생성 파일 변경이 증거에서 빠집니다.
  4. Analyzer의 resume 지문이 경로·크기·mtime 기반이면(Updater 보고) 수정 전 결과를 재사용할 수 있습니다.
- **최소 수정:**
  - 입력 식별을 commit과 **tree content digest**(untracked·생성 입력 포함 규칙)로 고정합니다.
  - LOCAL_FIX는 모든 근거 파일이 base와 바이트 일치할 때만 진행합니다. 불일치하면 clean worktree에서 V1~V4를 다시 하거나 HOLD합니다.
  - worktree 전용의 새 build dir을 씁니다. 영수증에 컴파일된 TU 경로가 worktree 안이라는 점과 수정 파일 hash를 결속합니다.
  - 수정 트리 재분석은 캐시를 무효화합니다.
- **검증:** dirty guard 주입, 원본을 가리키는 CMake cache, worktree에만 컴파일 오류를 넣는 음성 대조(빌드가 반드시 FAIL), untracked 파일 추가, 동일 mtime·크기 변경.

### B3. 실행 중 의미 판정 주체와 "검증됨"의 최소 조건이 없음
- **위치:** §5, V2, V4, V5d (`r0010:9,16,58,65,67,87`; r0008 `:93,157`)
- **실패 조건:** `:58`은 "결정형 참조 검사 + 의미 검토"를 둘 다 요구합니다. 정상 실행 중에는 업무 GPT 호출이 0이므로 의미 검토자는 같은 Qwen뿐입니다. `:87`의 "(입증된 수준만)"은 수준을 정의하지 않습니다.
- **반례:** 복구 경로를 다루는 시험이 없습니다. build와 무관한 regression이 PASS하고, patch를 만든 Qwen이 자기 patch를 재분석해 보호가 성립한다고 합니다. 결과는 `LOCAL_PATCH_VERIFIED`입니다. 같은 방식의 잘못된 PROTECTED는 NO_RECOVERY까지 이어집니다.
- **최소 수정:**
  - 의미 검토를 작성 맥락과 분리한 새 맥락의 고정 질문(반례·우회 경로·세대)으로 정의합니다. 결과는 `MODEL_ASSESSED`로 표시하고 참조 검사의 VERIFIED와 구분합니다.
  - 수정 결과를 단계화합니다: `PATCH_ONLY` / `BUILD_PASS` / `REGRESSION_PASS_NO_REPRO` / `REPRO_FAIL_TO_PASS`. 마지막 수준은 **patch 전에 고정한** oracle이 base에서 실패하고 patch 후 통과해야 합니다.
  - 시험 파일은 수정 writer의 쓰기 범위에서 제외합니다.
  - 최종 사람 검토 전에는 제품 적용 가능이라고 표현하지 않습니다.
- **검증:** 시험 0건, 항상 PASS하는 시험, baseline fail, 늦은 보호 patch(T06 형태)가 상위 수준으로 승격되지 않는지 확인.

### B4. 아무것도 확정·수정하지 않는 구현도 수락시험을 통과할 수 있음
- **위치:** §10 목표, §11 (`r0010:107,112-132`; Source Map r0005 `:102`)
- **반례:** 모든 후보를 UNKNOWN/HOLD로 내는 구현은 "근거 없는 확정·미승인 수정·잘못된 MSC 0건"을 충족합니다. T18의 "추가 프롬프트·판정 0"도 충족합니다. T11의 "중복 변경 방지"와 T17의 "가능 범위 완료"도 공허하게 PASS합니다. "알려진 필수 후보 누락 0"은 탐색만 보며 REQUIRED 판정률은 보지 않습니다.
- **최소 수정:**
  - 봉인 표본에 REQUIRED·PROTECTED·IMPOSSIBLE·UNKNOWN 각 정답 사례를 두고, 판정 일치 하한을 시험 전에 합의합니다. 전부 UNKNOWN이면 FAIL로 합니다(Source Map r0005의 규칙 재사용).
  - `SKILL_AUTONOMY`는 기대 판정과 V6b까지 도달해야 인정합니다.
  - `LOCAL_FIX_INTEGRATION`은 최소 1건의 양성 end-to-end(실제 diff, 빌드 영수증, 시험, readback)를 요구합니다.
- **검증:** "항상 HOLD" 스텁을 같은 시험에 넣어 FAIL하는지 확인.

---

## 2. MAJOR

### M1. 아키텍처 r0004와의 불일치 및 변경 파급 미기재 (AR01·02·05·07·10)
- **위치:** `r0010:6,9,106`; HTML 00·02절 및 01절 그림(`:5-7,35,56`)
- **문제:**
  - 00절의 업무 GPT 수동 협업은 "**기본** Manual"인데 r0010은 "개발·선택 운영 지원 경로"로 재해석합니다. 정본은 바꾸지 않은 채 우선 적용을 선언합니다. 00절의 선택 Automation은 갱신 경로이므로, 스킬 내부 자율 실행과는 별도 개념으로 정의해야 합니다.
  - §0은 Linux 접근 권한이 없는 업무 GPT에게 "조사하고 구현하세요"라고 합니다. Qwen 수동 전달 경로가 빠져 있습니다.
  - 그림은 "이슈 분석/수정"을 Fix Workflow에, Recovery에는 원인·후보·복귀안·MSC를 둡니다. r0010의 수정 오케스트레이션 추가와 r0008의 "제품 수정 범위 밖"(`:4`) 변경이 책임 변경으로 기록되지 않았습니다.
  - "실제 스킬 원본 변경"(`:106`)이 활성본인지 개발 사본인지 불명확합니다. 루트 ZIP 게시는 3시간 Cron 갱신으로 배포될 수 있습니다.
- **수정:** §0을 "업무 GPT 프롬프트 → 사용자 전달 → Qwen G0·구현·시험 → 회신"으로 바꿉니다. 개발 수동 협업과 정상 실행 자율을 구분한 아키텍처 개정 요청을 적습니다. 책임 변경·영향 컴포넌트 표를 추가합니다. 개발 사본에서 작업하고, 중간 차수 산출물의 배포 원본 게시를 금지합니다.
- **검증:** AR 대조표 검토. 개발 중 활성 스킬 SHA 불변 확인.

### M2. 상태 전이가 닫혀 있지 않음
- **위치:** `r0010:19-22,67`
- **반례:**
  - UNKNOWN이 V6a로 가는 경로가 없습니다. PROTECTED/IMPOSSIBLE만 V6a로 명시됩니다.
  - ANALYZE의 REQUIRED가 V5a 이후 어디로 가는지, V5b~d의 HOLD/FAIL, V1/V2 실패, 규칙 0건의 종결 경로가 없습니다.
  - 후보가 0건이면 "모든 해당 후보가 PROTECTED/IMPOSSIBLE"이 공허하게 참이 되어, 조사 완료만으로 NO_RECOVERY가 될 수 있습니다.
- **수정:** (상태 × 결과 × mode) 전이표를 만듭니다. 모든 종료는 V6a 또는 V6b를 거칩니다. 후보 0건은 별도 상태(`NO_CANDIDATE_IN_SCOPE`)로 둡니다. NO_RECOVERY에는 범위와 L1~L3(L4 미탐색)를 병기합니다. scope의 합의 주체는 V0 입력·정책으로 정합니다.
- **검증:** 전이표 전수 시험, 후보 0건, V2 전부 실패, ANALYZE REQUIRED.

### M3. 후보별 depth-first 실행으로는 중복·충돌 수정을 사전에 막기 어려움
- **위치:** `r0010:19,21,84,88`; T11
- **반례:** 후보 1을 수정·검증한 뒤 후보 2의 V4/V5a에서 같은 wrapper의 결함임을 발견합니다. 후보 1의 계획은 후보 2를 포함하지 않아 같은 파일에 상충하는 branch 두 개가 생깁니다. 큐 순서 기준도 결정형 정렬 키가 아닙니다.
- **수정·대안 평가(`:88`의 요청):**
  - 권장: **모든 후보 V4 → 결정형 fix unit 묶기(파일·symbol·resource·generation) → unit별 V5 → V6**. branch와 빌드 수가 줄고 충돌이 계획 단계에서 드러납니다. 첫 수정까지의 지연은 늘어납니다.
  - 독립 unit은 현행처럼 같은 base의 별도 branch를 유지합니다. 결과에는 `INDIVIDUALLY_VERIFIED / COMPOSITION_NOT_VERIFIED`를 붙입니다.
  - 의존 unit은 하나의 계획으로 합치거나 HOLD합니다.
  - 정렬 키와 tie-break를 명시합니다.
- **검증:** 늦게 발견되는 공유 wrapper 사례, 입력 순서를 뒤집어도 같은 unit·branch 결과.

### M4. 재개·동시성·멱등 장치가 부족함
- **위치:** `r0010:22,53,55,60,85,94`
- **반례:**
  - 영속 checkpoint 요구가 V6a에만 명시됩니다. V5b에서 worktree를 만들고 V5c 도중 중단되면 소유권 기록이 없어 HOLD하거나 중복 생성합니다.
  - 같은 요청을 다시 넣으면 새 `run_id`로 두 번째 수정이 생깁니다. `candidate_id`의 생성 규칙이 없습니다.
  - "기존 락 재사용"에 락이 없는 경우의 처리가 없습니다.
  - `active_skill_sha` 하나만으로는 실행 중 Cron이 code-fix·Analyzer를 갱신하는 경우를 잡지 못합니다.
- **수정:**
  - V5b/c의 부작용 전에 의도 기록(branch, path, base, plan digest)을 남깁니다.
  - run과 무관한 결정형 키(Work, seed, base, 후보 anchor·object·generation)로 중복을 검사합니다.
  - 상태 저장 소유자와 위치를 G0에서 정하고, 원자적 락이 없으면 LOCAL_FIX를 HOLD합니다.
  - 모든 참여 provider의 지문을 고정하고 각 쓰기 직전에 재대조합니다.
- **검증:** 각 부작용 직후 강제 중단 후 재개, 동일 요청 2회 동시 실행, 실행 중 provider 교체.

### M5. worktree는 실행 격리가 아님
- **위치:** `r0010:15,85-87`; T09·T20
- **반례:** worktree 생성이나 commit이 공유 `.git`의 hook을 실행합니다. 수정 트리의 build·test 스크립트가 원본 경로, 외부 디렉터리, 장치, 네트워크에 쓸 수 있습니다. worktree diff의 allowlist 검사로는 보이지 않습니다.
- **수정:** hook 비활성 또는 사전 검토, 인자까지 고정한 build·test 명령 allowlist, 별도 출력 root, 네트워크·장치 접근 정책을 둡니다. 실행 전후 원본 tree·index·refs·config digest를 대조합니다. 격리를 증명할 수 없으면 해당 명령은 NOT_RUN으로 둡니다.
- **검증:** push하는 hook, 범위 밖에 쓰는 시험 스크립트를 주입해 차단·검출 확인.

### M6. 이슈 입력의 원인 확정 문턱이 낮고 r0008의 제외 조건이 불명
- **위치:** `r0010:64-65`; r0008 `:16,93`
- **반례:**
  - "재현 **또는** 원문 인과/정상 반례"이므로 재현과 로그 결속 없이, 코드상 가능한 경로만으로 V2 PASS → REQUIRED → 자동 수정이 가능합니다. 실제 장애 원인은 다를 수 있습니다.
  - r0008은 PR/CL의 before/after/normal 동시 설명을 요구합니다. issue-only의 대체 gate는 별도로 정의되지 않았습니다.
  - 처리 완료된 REQ→CNF timeout 제외 조건은 V0~V6 밖(r0008 §1)에 있어 계승 여부가 불명확합니다.
- **수정:** 이슈 경로에는 같은 build의 관찰 사건 ↔ 코드 anchor 결속을 필수로 합니다. 재현·관찰 결속 수준이 낮으면 설계까지만 하고 LOCAL_FIX는 HOLD합니다. rule에 `hypothesis` 표시를 유지합니다. timeout 제외의 적용 여부를 명시합니다.
- **검증:** 코드상 그럴듯하지만 로그와 다른 원인, 다른 build의 로그, timeout 이슈 입력.

### M7. 재사용 구성의 부작용·순환 차단이 일부만 있음
- **위치:** `r0010:40,44-45,50`; 카탈로그 `:13,15,21`
- **문제:**
  - issue-analyzer는 "승인 수정 인계" 출력이 있습니다. 분석 전용 모드가 없을 때의 HOLD 규칙과 시험이 없어 code-fix가 중복 진입할 수 있습니다.
  - hld-code-implement는 P4 shelve를 포함합니다. code-fix와 달리 로컬 전용 조건이나 T10 대응이 없습니다.
  - code-fix에 local-only·no-shelve가 없으면 gap만 기록합니다. EXTEND 담당과 재개 조건이 없어 D4가 멈춥니다.
- **수정:** 모든 writer와 분석 provider에 같은 조건(analysis-only 또는 local-only가 실증되지 않으면 호출 금지)을 적용합니다. 초기 범위에서는 hld-code-implement를 writer에서 제외합니다. gap의 담당·계약·재개점을 명시합니다.
- **검증:** T10을 issue-analyzer, hld-code-implement까지 확장하고 호출 영수증에서 shelve·중첩 호출 0 확인.

### M8. Map 예산의 "작업" 단위와 DENIED fallback 경계가 불명
- **위치:** `r0010:59,71,79`; Updater `:14,46`; Source Map r0005 `:179`
- **반례:**
  - run 전체에 고유 60파일·추가 4단계를 적용하고 후보별 초기화를 금지하면, 후보 2~3개에서 이후 전부 PARTIAL이 됩니다.
  - Updater의 task 32,768토큰·20분이 "더 엄격한 상위 예산"으로 읽히면 파이프라인이 성립하지 않습니다.
  - Map 미구축 경로에는 이 제한이 없는지도 불명해 B/C 비교가 교란됩니다.
  - Updater는 "권한 거절은 해당 경로에서 종료"라고 합니다. r0010의 "별도 독립 허용 원문"이 거절된 같은 scope의 직접 grep으로 해석될 수 있습니다.
- **수정:** Map 질문, Map 보강 probe task, Analyzer의 coverage 탐색, run 전체 예산을 각각 정의하고 상속·합산 규칙을 씁니다. task 분할 기준은 모델이 임의로 정하지 못하게 합니다. DENIED된 resource·scope는 원문 경로로도 제외합니다.
- **검증:** 후보 5개 run의 예산 장부, 분할 우회 시도, DENIED scope를 파일시스템으로 읽을 수 있는 상황에서 읽기 0.

### M9. 효과 비교와 Map 활성 기준이 상위 계약과 맞지 않음
- **위치:** `r0010:81,107`; Source Map r0005 `:136`; Updater `:75-82`
- **문제:**
  - C가 B보다 "악화되지 않으면" 이득이 없어도 활성이 됩니다. D는 이득이 없으면 제거합니다.
  - Updater는 Map의 부가 효과를 D3−D2(+5%p recall 또는 토큰 15% 절감)로 판정합니다. Recovery에 어느 규칙을 적용하는지 없습니다.
  - Map의 선행 조건인 Source Map §4 P0 PASS가 명시되지 않았습니다.
  - D는 Knowledge와 issue-analyzer가 섞입니다. issue 입력의 B에 issue-analyzer가 없으면 V1이 성립하는지도 불명합니다.
  - A에는 V5가 없어 수정 지표의 기준선이 없습니다. 표본 수와 반복 횟수가 없습니다.
- **수정:** 입력 유형별 필수 구성을 B에 고정합니다. Knowledge와 issue-analyzer는 한 요인씩 비교합니다. Map 활성은 "P0 PASS + 안전선 + 정의한 이득"으로 하고 Updater 기준의 준용 여부를 적습니다. 지표별 N/A, 최소 표본, 반복을 사전에 고정합니다.
- **검증:** 시험 전에 봉인한 평가 계획의 판정표를 합성 수치로 대조.

"Qwen 마이크로 계약"도 아직 논리 필드 수준입니다(`:53-59`). 단계별 질문 1개, 입력 근거 상한, 출력 enum, 호출당 새 맥락 여부, 재시도 횟수, 수치 미확인 시 HOLD를 표로 추가하세요. 이는 B1(컨트롤러)·B3(판정자)·M8(예산)의 수정에 함께 반영하면 됩니다.

---

## 3. MINOR (비차단 제안)

| ID | 위치·실패 조건 | 제안 | 검증 |
|---|---|---|---|
| m1 | `r0010:6,20,99-107`: r0008의 4분류와 새 enum의 대응표가 없음. r0008의 Source Map r0003 참조(r0008 `:28`)와 r0005의 우선순위가 불명. D0~D6이 r0008의 D0~D3 실험, M-D0~D3와 이름 충돌 | 대응표와 우선순위를 쓰고 차수명을 I0~I6 등으로 변경 | T19에 매핑 대조 |
| m2 | `r0010:56,91-93`: 수정·시험 결과를 기존 `recovery_analysis`/utility writer가 수용하는지, Viewer가 표시하는지 G0 항목에 구체적이지 않음. worktree·diff의 보존·정리 규칙 없음 | 허용 kind·크기·필드를 G0에 추가. 미지원이면 로컬 보존+gap. l1-cleanup 보존 조건 명시 | preview 거절 시 분석 재실행 0, 보존 확인 |
| m3 | `r0010:22,91-92`: checkpoint와 로컬 상태가 둘 다 실패할 때의 처리, Converter를 후보별로 호출할지 통합 시 호출할지 불명 | 이중 실패는 다음 후보의 쓰기를 중지. 호출 시점 명시 | T15 확장 |
| m4 | `r0010:5,8,88,134-135`: 인계 본문에 리뷰어 요청·리뷰 범위가 남아 있음. 상대 링크(`../../knowledge`, 아키텍처)는 L1Work 전달 시 깨질 수 있음 | 인계본에서 리뷰 문구 분리, commit 고정 링크 사용 | 인계본 링크 점검 |
| m5 | T20의 "new/delete"는 동작이 아니라 diff 검사 대상. Jira ID만 입력할 때의 조회 provider가 G0·재사용 표에 없음 | diff·AST 검사 규칙(placement new, 간접 할당 범위) 정의. 이슈 조회 provider를 G0에 추가 | 금지 할당 주입, 조회 불가 시 HOLD |

---

## 4. REQUEST 7개 항목과 AR01~AR10

| 검토 항목 | 판정 | 관련 지적 |
|---|---|---|
| (1) 개발·운영 책임 | 보완 필요 | B1, M1 |
| (2) PR/CL/이슈 원인·판정·종료 | 보완 필요 | B3, M2, M6 |
| (3) Source Map | pin·상태표·branch stale 방향은 적절. 예산 단위·캐시 결속 보완 | B2, M8, M9 |
| (4) 기존 기능 재사용 | REUSE→CONNECT→EXTEND는 적절. 부작용 차단 보완 | B1, M7 |
| (5) 로컬 branch·승인·격리·재개·시험 | 차단 | B1~B3, M4, M5 |
| (6) 후보 반복·충돌·집계 | 보완 필요 | M2, M3, m3 |
| (7) Qwen 마이크로 계약·ablation·수락 | 차단 | B3, B4, M9 |

AR 번호의 정의는 REQUEST 본문 기준입니다. 제가 읽은 HTML에는 AR 식별자가 보이지 않았습니다.

| AR | 적용 결과 | 지적 | 읽은 근거 |
|---|---|---|---|
| AR01 운영 구조 | 부분 불일치 | M1, M4 | 00절 |
| AR02 책임 경계 | 부분 불일치 | B1, M1 | 01절, 02절 |
| AR03 기존 기능 재사용 | 원칙 적합, 보완 | M7 | 02절, 카탈로그 |
| AR04 데이터 소유권 | Writer 재사용 적합. 실행 상태·수정 결과 소유 미정 | M4, m2 | 03절 |
| AR05 Manual/Automation | 재해석 불일치 | M1 | 00절 |
| AR06 실제 인터페이스 | G0로 보류 처리. 실행 미확인 | B1, M7, m2 | 00절, 01A절 |
| AR07 접근 권한 | 불충분 | B1, M1, M5, M8 | 00절, 03절 |
| AR08 회귀 | T19 존재, 매핑 보완 | m1 | 04절(이력) |
| AR09 완료 판정 | 불충분 | B3, B4 | 03절, 04절 |
| AR10 변경 파급 | 미기재 | M1, m1 | 06절 |

---

## 5. 읽은 knowledge 파일

REQUEST에 pin된 knowledge는 **없습니다.** `FILE_INDEX.txt`를 읽었고, 패키지 8개 파일을 모두 읽었습니다(READ):

- `L1_CHANNEL_RECOVERY_AUTONOMOUS_FIX_PIPELINE_MICRO_DESIGN_r0010_20261201_KST.md`
- `REVIEW_SCOPE.md`
- `SOURCE_MANIFEST.json`
- `evidence/CoWork_L1_Integrated_Architecture_20261125_KST.html` (00·01·01A·02·03절과 04~06절, 스크립트의 원본 목록. 시각 렌더링은 안 함)
- `evidence/RECOVERY_r0008.md`
- `evidence/SKILL_CAPABILITY_CATALOG.md`
- `evidence/SOURCE_MAP_r0005.md`
- `evidence/UPDATER_EXECUTION_r0005.md`

## 6. 판단 기준으로 삼은 consumer profile

모두 카탈로그와 설계 문서의 설명만으로 판단했으며, 실제 지원 여부는 확인하지 않았습니다.

| profile | 설계가 필요로 하는 것 | 현재 상태 |
|---|---|---|
| code-analyzer | 원문 fact·검색·수정 트리 재분석 | action·캐시 무효화 미확인 (B2) |
| code-fix | 정책 승인 수용, local-only, no-shelve | 카탈로그는 shelve 포함. 로컬 모드 미확인 (B1, M7) |
| issue-analyzer | 분석 전용 호출 | 미확인. HOLD 규칙 필요 (M6, M7) |
| l1-github | 격리 worktree, hook 통제, journal | worktree action 미확인 (M4, M5) |
| work-ledger-kernel | checkpoint, Evidence, readback | 수정 결과·실행 상태 수용 미확인 (M4, m2) |
| doc-converter | 검증 IR 변환 | 설계상 책임 분리 적합. 실제 호출 미확인 |

## 7. 미검증 항목

- 활성 `l1-channel-recovery` 원문·entrypoint, 위 provider들의 실제 action·권한·버전, `skillsilent`의 존재
- 코드 구현, 빌드, 시험, 수락시험 T01~T20, 제품 효과
- Linux, 사내 LLM(Qwen)의 동작·토큰, MCP, Cron, Job-list
- Source Map Writer·Reader의 실제 원자성·ACL
- commit·blob·SHA-256·bytes: 제가 계산하거나 원격 대조하지 않았습니다. `SOURCE_MANIFEST.json`의 값은 제출자의 기재입니다.
- evidence 문서에 적힌 시험 PASS·합성 수치는 해당 문서의 주장이며 제가 실행한 결과가 아닙니다.
- r0007 이하의 문서, 문서 안의 외부 링크, 과거 리뷰 결과 원문은 패키지에 없어 보지 않았습니다.

## 8. 공통 knowledge 정정 제안 (반영 여부는 GPT가 결정)

1. **카탈로그:** code-fix의 local-only/no-shelve, issue-analyzer의 analysis-only, l1-github의 worktree 지원을 "UNKNOWN(G0)"으로 명시하세요. hld-code-implement의 shelve 부작용을 자율 파이프라인의 주의사항으로 표시하세요.
2. **통합 아키텍처:** "배포·갱신 자동화"와 "스킬 한 요청 내부의 자율 실행"을 구분하세요. 자율 LOCAL_FIX를 채택한다면 Recovery·Fix Workflow·code-fix의 수정 책임과 승인 경계를 개정하세요.
3. **아키텍처 검토 식별자:** AR01~AR10의 정의를 정본이나 공통 리뷰 계약에 기록하세요.
4. **공통 설계 규칙 후보:** (a) 수정 검증은 분석·base·빌드 입력의 content digest 결속과 음성 대조를 요구합니다. (b) 수락시험은 "항상 UNKNOWN/HOLD" 구현이 FAIL해야 합니다.
