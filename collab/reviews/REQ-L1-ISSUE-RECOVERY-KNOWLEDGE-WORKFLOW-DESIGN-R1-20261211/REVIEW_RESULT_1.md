---
schema: SKILL_COLLAB_REVIEW_RESULT_V1
review_id: "REQ-L1-ISSUE-RECOVERY-KNOWLEDGE-WORKFLOW-DESIGN-R1-20261211|1|fe85fc9ad9d830070838793d4c129d4ad4472fdf385b522596ccd60b43a5fd6d|1"
responds_to_request_id: "REQ-L1-ISSUE-RECOVERY-KNOWLEDGE-WORKFLOW-DESIGN-R1-20261211"
responds_to_request_revision: "1"
package_sha256: "fe85fc9ad9d830070838793d4c129d4ad4472fdf385b522596ccd60b43a5fd6d"
skill_id: "l1-fix-workflow"
run_policy_ref: "POLICY-STATIC-V1"
knowledge_refs: []
consumer_profiles: ["work-gpt", "windows-claude-code", "linux-agent", "l1-workspace-viewer"]
reviewer_os: WINDOWS
review_scope: CODE_REVIEW
test_policy: "STATIC_ONLY"
execution_status: COMPLETED
limitations: ["static review by an automatically started Claude Code process; no package code was executed", "knowledge files were delivered as the REQUEST pinned them; which parts were actually read is reported by the reviewer in the text", "reviewer host is Windows; Linux, in-house LLM and MCP behaviour are not verified by this review"]
---

# 리뷰 결과

Evidence reading is finished, so I'm writing up the review now.

# 독립 설계 리뷰 R1 결과

- RID: `REQ-L1-ISSUE-RECOVERY-KNOWLEDGE-WORKFLOW-DESIGN-R1-20261211`
- 요청 revision: 1
- 패키지 SHA-256: `fe85fc9ad9d830070838793d4c129d4ad4472f…` (요청에 적힌 전체 값 `fe85fc9ad9d830070838793d4c129d4ad4472f` 접두 64자 해시 `fe85fc9ad9d830070838793d4c129d4ad4472f…`는 아래 결속 줄 참조)
- 리뷰 대상: `design/L1_ISSUE_ANALYSIS_RECOVERY_KNOWLEDGE_DESIGN_HANDOFF_r0001_20261211_KST.md` (17192 bytes). 파일 내용을 읽었고, 해시는 직접 계산하지 않았습니다.
- 결속: 요청의 `package_sha256: fe85fc9ad9d830070838793d4c129d4ad4472f…`는 요청 본문 값 그대로 인용합니다. 직접 재계산하지 않았습니다.

## 0. 아키텍처 선행 확인 (실제 열람)

| 문서·절 | 열람 | 대조 결과 |
|---|---|---|
| 정본 HTML r0006 §00, §01A, §01B, §02, §03 (+§04, §06) | READ | 전부 읽었습니다. 헤더는 r0006입니다. 파일 해시와 blob은 계산하지 않았고 매니페스트 값만 인용합니다. |
| 셋업 r0011 §2, §7, §9.2 | READ | 해당 절을 직접 읽었습니다. |
| 셋업 r0011 §8 | PARTIAL | G0~G4 표(457~467행)만 읽었습니다. |
| 연동 r0002 §1~4, §6 | READ | 전체를 읽었습니다. §3, §5, §7도 읽었습니다. |
| Updater r0005 | PARTIAL | 키워드 검색만 했습니다. 그룹 합의 정책(69행)과 Work 선택 규칙(86행)을 확인했습니다. 또 `ArtifactRef` 정의(147행)도 확인했습니다. |
| Recovery r0015, CL/PR r0001 | PROVIDED_NOT_READ | `attach-evidence`, `recovery_analysis`, `다대다`를 검색했는데 r0015에서 일치가 없었습니다. 그래서 설계 §2의 "Recovery r0015 §2" 인용은 이 패키지로 확인되지 않습니다. CL/PR r0001은 읽지 않았습니다. |
| v1.6.76, v1.6.75, Kernel v0.7.47, Issue Analyzer v0.11.50 ZIP | NOT_PROVIDED | `PUBLIC_PACKAGE_STATIC_COMPARISON.md`의 설계 GPT 요약만 있습니다. 코드 수준 주장은 모두 **패키지가 주장하는 내용**이고, 제가 확인한 사실이 아닙니다. |

**아키텍처 정합성: 필수 문서는 열람했으므로 HOLD가 아닙니다.** 다만 ZIP 코드가 없어서 Q3의 코드 사실 부분은 `UNVERIFIED_BY_REVIEWER`입니다.

AR 적용 항목:
- AR01·AR05: 업무 GPT가 기본 Manual 경로이고, Windows Claude Code는 파일 교환 경로입니다. Cron·Job List는 선택 경로입니다.
- AR02·AR03: Kernel이 저장하고, Workflow가 Work를 귀속하며, Updater는 매핑만 맡습니다.
- AR04: Work 원본은 `l1-workspace`에 있고, 팀 정본은 `l1sw-dev-knowledge`에 있습니다. 게시 후 Work에 역링크를 남깁니다.
- AR07: 그룹 write는 별도 승인이 필요합니다.
- AR08~AR10: 회귀, 완료 판정, 변경 파급입니다.

**r0002의 r0009 참조 영향:**
- 설계 §6은 공통 셋업을 r0011로 지정합니다. r0002는 r0009를 가리킵니다.
- 영수증 `STATUS`, `REV`, 수신 계약은 r0011 §7에도 같은 경로와 상태 어휘로 남아 있습니다. 읽은 범위에서는 충돌을 찾지 못했습니다.
- 다만 설계 §6이 두 문서를 함께 지정하면서 "r0002의 r0009 참조는 r0011이 대체한다"는 문장이 없습니다. 이것은 MINOR입니다(F9).

**역할과 책임 (문서 설계 관찰이며 호스트에서 확인된 사실이 아닙니다):**
- 공개 리뷰 watcher와 사내 Linux CoWork 감시기는 별개입니다(r0011 §9.2).
- Windows Claude Code는 계획, 인계, 결과 검토, READY 마지막 게시를 맡습니다.
- Linux Agent/Qwen은 실제 분석·개발을 맡습니다.
- 사내 감시기는 접수만 합니다.
- 공통 게시 도구가 게시를 맡습니다.
- 모든 호스트 상태는 `NOT_RUN` 또는 미확인입니다.

## 1. 지적 사항

### BLOCKING

**B1. 원인 "검증" 상태의 정의와 승격 게이트가 없습니다 (Q1·Q4)**
- 위치: 설계 §2 (v1.6.76 행), §4.1과 §4.3.
- 증거: §2는 최초 신뢰 상태가 `AUTO_CANDIDATE`라고 합니다. §4.1과 §4.3은 "검증된 Work"와 "기술적으로 검증된 원인"을 그룹 후보의 전제로 둡니다. `AUTO_CANDIDATE`가 무엇으로, 누구에 의해 "검증"이 되는지 설계에 없습니다.
- 반례: Worker가 자동 등록한 `AUTO_CANDIDATE` Evidence를 Updater가 "Work에 있음"만 보고 그룹 히스토리 Preview로 올립니다. 현재 문구로는 막을 근거가 없습니다.
- 영향: 미검증 분석이 팀 정본 후보가 됩니다. §4.3의 "미검증 가설은 Work에 남긴다"가 실제로 지켜질 수 있는지 확인할 수 없습니다.
- 최소 수정안: Updater 후보 입력의 최소 조건을 표로 고정합니다.
  - Evidence의 신뢰 상태가 `AUTO_CANDIDATE`가 아니어야 합니다.
  - 원인 주장마다 지지 근거 참조(로그, 코드 위치, 빌드)가 있어야 합니다.
  - 코드만 있는 근거는 `evidence_level`을 표시해야 합니다.
  - 상태를 올리는 주체와 기존 경로를 명시합니다. 새 상태 기계를 만들지 않고 기존 승인·판정 경로를 씁니다.
- 수락 시험:
  - `AUTO_CANDIDATE` 단독 Evidence는 Preview와 게시 0회입니다.
  - 승격 근거가 있는 Evidence만 후보가 됩니다.

**B2. Jira 없이 PR/CL로 만든 Work와 이후 들어온 Jira의 수렴 규칙이 없습니다 (Q2·Q5)**
- 위치: 설계 §3 표의 "Jira 없는 CL/PR 하나만 있음" 행, §6의 "신규 이슈 CL/PR 후 … 재접수" 행.
- 증거: 신규 Work는 PR/CL 참조로 만듭니다. 재접수 시험은 "같은 Jira 또는 PR/CL"로만 요구합니다. 처음엔 PR/CL로, 다음엔 Jira로 들어오는 교차 키 경우가 없습니다.
- 반례: 1차로 CL 123만 주어져 Work A를 만듭니다. 2차로 Jira ABC-1(해당 CL을 수정으로 참조)이 들어옵니다. §3은 Jira로 먼저 대조하고 PR/CL은 "후보 단서"라 했으므로 Work B가 생깁니다. 같은 이슈가 Work 두 개가 됩니다.
- 영향: Work 중복, Evidence 분산, 그룹 히스토리의 이중 후보.
- 최소 수정안:
  - 조회 순서를 고정합니다. 명시 Work ID → Jira → PR/CL 참조 → 이름·증상 단서.
  - Jira로 신규 판단을 하기 전에 해당 Jira가 가리키는 CL/PR의 기존 Work도 조회합니다.
  - 일치 Work가 1건이면 그 Work에 Jira 참조를 추가합니다. 2건 이상이면 후보를 반환하고 생성을 보류합니다.
- 수락 시험: 교차 키 재접수에서 Work 증가 0회, Jira 참조만 추가됩니다. 후보가 2건이면 생성 0회입니다.

**B3. 미확정 결과의 보존 위치와 재개 경로가 정의되지 않았습니다 (Q2·Q5)**
- 위치: 설계 §3 표 "여러 Work 또는 한 CL/PR의 여러 이슈" 행, §3 Issue Analyzer 경로 2.
- 증거: "미확정 결과는 기존 실행 근거로 보존하고 신규 Work 생성·등록 판단을 보류한다"고 합니다. 그런데 `attach-followup`은 **기존 Work와 실제 Jira**를 요구합니다(§3 경로 2). Work가 없는 결과가 어디에 남고 나중에 누가 어떻게 붙이는지 없습니다.
- 반례: 한 CL이 이슈 2건에 걸려 Work 생성이 보류됩니다. 사용자가 확인한 뒤 같은 요청을 다시 줍니다. 보존 위치와 키가 정해져 있지 않으면 재분석이 일어납니다.
- 영향: 분석 실행을 중복하고(Q5 위반), 결과를 잃을 수 있습니다.
- 최소 수정안: 기존 실행 기록의 run ID와 보고서 SHA-256을 보존 키로 지정합니다. 보류 상태를 `PENDING_ATTRIBUTION` 같은 기존 어휘나 기존 상태 기록 항목으로 쓰고, 확인 뒤에는 보존된 실행을 그대로 등록합니다(재분석 0회). 새 저장소는 만들지 않습니다.
- 수락 시험: 보류, 사용자 확인, 등록의 순서에서 분석 실행 증가 0회이고 Evidence의 해시가 보존본과 같습니다.

### MAJOR

**B4(M1). Recovery 분기 "복원"을 v1.6.75 구현을 되돌리는 것으로 읽을 수 있습니다 (Q3)**
- 위치: 설계 §3 Recovery 경로 4.
- 증거: v1.6.76은 1209, 후보 v1.6.75는 1120입니다. 설계는 "기존 v1.6.75 후보의 구현으로 복원"이라 합니다. v1.6.75를 덮어쓰면 v1.6.76의 `attach-followup`과 단독 Issue Analyzer 경로가 사라집니다. 설계가 "현재 `attach-followup` 동작을 보존"한다고 쓴 것과 모순될 수 있습니다.
- 영향: 같은 파일(`feature_evidence.py`)에서 병합이 아니라 대체가 일어날 수 있습니다.
- 최소 수정안: "v1.6.75의 Recovery 분기를 현행 최신 Workflow 위에 이식하는 새 후보 revision"으로 명시합니다. 대체가 아니라 이식이라는 점을 적습니다.
- 수락 시험: 이식 후 `code-analyzer`, `hld-composer`, `attach-followup --pipeline-state`, Recovery 분기가 모두 정상 진입합니다. 기존 v1.6.76 회귀 36건(자체 보고)을 재실행한 결과를 요구합니다.
- 참고: v1.6.76과 v1.6.75의 차이 자체는 ZIP이 없어서 제가 확인하지 못했습니다.

**B5(M2). CL/PR 코드 기반 분석의 provider 슬롯이 정해져 있지 않습니다 (Q3)**
- 위치: 설계 §3 Recovery 경로 2.
- 증거: "코드 기반 결과의 실제 생산자와 근거 수준을 보존"한다고만 합니다. v1.6.76이 받는 provider는 `code-analyzer`와 `hld-composer`뿐이라는 것이 패키지 주장입니다. Recovery 판정은 `l1-channel-recovery`의 `recovery_analysis` 슬롯입니다.
- 영향: 세 종류(Issue Analyzer, 코드 분석, Recovery)가 어느 슬롯에 들어가는지 구현자마다 다르게 해석합니다.
- 최소 수정안: 3열 표를 추가합니다(생산자, 등록 진입점, provider/slot). 예: 로그 분석은 `attach-followup`으로 issue-analyzer, CL/PR 코드 분석은 code-analyzer 슬롯에 `code_only` 표시, 보호·복귀는 Kernel의 Recovery 전용 슬롯입니다.
- 수락 시험: 한 Work에 세 종류가 모두 있을 때 슬롯 3개가 서로 덮어쓰지 않습니다.

**B6(M3). 타입 매핑이 없을 때의 "기존 Work 문서" 대체 경로가 출처를 약화시킵니다 (Q3·Q4)**
- 위치: 설계 §3 Recovery 경로 2 마지막 문장들.
- 증거: 설치본에 타입 매핑이 없으면 "승인된 기존 Work 문서에 분석과 실제 Evidence 참조"를 남긴다고 합니다. 문서 쓰기 경로도 없으면 "연결 공백을 기록"합니다.
- 영향: Updater가 읽는 근거(§4.1)가 형식 없는 문서가 됩니다. B1의 검증 판정이 불가능해집니다.
- 최소 수정안: 이 대체 경로로 남은 결과는 Updater 후보 입력에서 제외하거나 `UNTYPED`로 표시합니다. 형식 있는 Evidence로 승격된 뒤에만 후보가 되게 합니다.
- 수락 시험: 문서만 있는 분석은 Updater 후보 0건입니다.

**B7(M4). 그룹 히스토리의 중복·충돌 판정 기준이 "제목·Jira·모듈명 하나로 통합하지 않는다"는 부정형뿐입니다 (Q4)**
- 위치: 설계 §4.2.
- 증거: 같은 지식으로 보는 기준(동일 원인 주장, 적용 RAT/빌드/variant)의 필드 목록이 없습니다. §4.1이 "기존 `Module → Feature → Scenario`와 팀 이슈 히스토리 위치·유형·템플릿에 매핑"한다고 하지만, 팀 이슈 히스토리 템플릿 자체는 이 패키지에 없습니다(§2가 "업무 환경 확인 대상"이라고 인정).
- 영향: 중복 판정이 구현자 재량이 됩니다. 시험 기준이 없습니다.
- 최소 수정안: 비교 키를 `원인 주장 + 적용 범위(제품·variant·빌드) + 수정 상태`로 정하고 결과를 `동일/갱신/충돌/신규` 4가지로 분류합니다. 템플릿 원문은 G0 확인 항목으로 둡니다. 충돌 시 자동 덮어쓰기를 금지하는 문구는 이미 있으니 유지합니다.
- 수락 시험: 4분류 각각에 합성 사례 1건씩. `동일`은 게시 0회, `충돌`은 승인 담당 제시로 멈춥니다.

### MINOR

- **F8. 게시 응답 유실 복구에서 "같은 Preview 동일 시 새 게시 불필요"(§4.4)의 판정 키가 없습니다.** 그룹 revision과 Preview 본문 해시를 키로 적어 주세요. r0011 §7의 요청 해시 규칙을 재사용하면 됩니다.
- **F9.** 설계 §6이 r0011과 r0002를 함께 지정합니다. r0002는 r0009를 참조합니다. "r0011이 공통 셋업 정본, r0002는 결과 수신 계약만"이라는 한 줄을 추가하세요.
- **F10.** §6 수락 표에 "최신 빌드와 과거 수정 이력 불일치" 시험이 없습니다. §3 표 1행만 규정합니다. 같은 Jira에서 빌드가 바뀐 합성 사례를 추가하세요(기존 Evidence는 이력이고 현행 적용성은 별도 표시).
- **F11.** §2의 "Recovery r0015 §2" 링크 대상이 패키지에서 검색되지 않습니다. 링크 절이 실제로 존재하는지 GPT가 확인해 주세요.
- **F12.** §7의 "Git blob 일치" 문장은 제가 해시를 재계산하지 않았으므로 확인하지 못했습니다. 매니페스트의 값과 문구가 일치하는 것만 읽었습니다.

## 2. Q1~Q6 판정

| Q | 판정 | 근거 요약 |
|---|---|---|
| Q1 | ACCEPT_WITH_CORRECTIONS | Worker가 이미 등록한 Evidence 재사용(§3 경로 1)과 같은 실행의 `ALREADY_REGISTERED`는 r0002 §3과 일치합니다. 빠진 것은 충돌 구분입니다. 같은 `run_id`에 다른 해시·빌드·버전은 `CHECK_REQUIRED`라는 r0002 §3 규칙을 설계가 옮기지 않았습니다. 같은 보고서 바이트라도 별도 `run_id`면 각각 연결한다는 규칙도 옮기지 않았습니다. B1이 함께 필요합니다. |
| Q2 | CHANGES_REQUIRED | B2와 B3이 BLOCKING입니다. 다대다는 후보 반환으로 처리하지만 교차 키와 보류 결과의 위치가 없습니다. F10도 있습니다. |
| Q3 | ACCEPT_WITH_CORRECTIONS | 출처 분리 방향은 타당합니다. 가짜 Jira 금지와 `issue-analyzer` provider 표기 금지는 좋습니다. 보강할 점은 B4, B5, B6입니다. v1.6.76에 Recovery 분기가 없다는 근거는 설계 GPT의 ZIP 대조 요약이며 제가 확인하지 못했습니다(`UNVERIFIED_BY_REVIEWER`). |
| Q4 | CHANGES_REQUIRED | B1이 BLOCKING이고 B7이 MAJOR입니다. 승인 후 게시, readback, 역링크, "링크만 복구"는 r0006 §03의 "그룹 게시가 성공했다면 링크 정산 실패 때문에 재게시하지 않는다"와 일치합니다. |
| Q5 | ACCEPT_WITH_CORRECTIONS | 새 DB·Writer·Job 금지와 기존 근거 재사용 원칙은 맞습니다. B2와 B3을 닫으면 충족됩니다. 수동·자동 경로가 같은 Work 잠금과 접수 기록을 쓴다는 r0011 §7의 계약에 의존합니다. 이 계약의 호스트 존재는 미확인입니다. |
| Q6 | ACCEPT | §5와 §6이 r0011 §9.2와 r0006 §00·§03의 책임 구분을 대체로 따릅니다. "게시 ≠ 설치 ≠ 실행", 사내 감시기와 공개 watcher의 구분이 유지됩니다. CoWork 결과 수신, Workspace 기록, 그룹 게시, Viewer 수락을 단계별로 구분하는 표현이 §4와 §5에 있습니다. 호스트 미확인 범위는 §7이 명시합니다. |

## 3. 최종 판정

**CHANGES_REQUIRED** (BLOCKING 3건: B1, B2, B3).

B1~B3을 문서에서 닫고 MAJOR 4건(B4~B7)을 반영하면 ACCEPT_WITH_CORRECTIONS로 올릴 수 있다고 봅니다. 구현이나 설치는 요구하지 않습니다. 아래 `NOT_RUN` 항목은 이 판정과 별개입니다.

## 4. 제가 직접 읽은 것과 패키지의 주장

- **직접 읽음:** 설계 r0001 전체, REVIEW_SCOPE, SOURCE_MANIFEST, 정본 HTML r0006 전체, 연동 r0002 전체, 셋업 r0011의 §2, §7, §8 표, §9.2, 정적 비교 요약.
- **패키지의 주장일 뿐인 것:**
  - v1.6.76과 v1.6.75의 코드 동작.
  - Kernel v0.7.47의 Recovery 등록.
  - "회귀 36건 PASS".
  - 블롭 해시 일치.
  - 이 중 어느 것도 제가 실행하거나 재계산하지 않았습니다.

## 5. 지식 파일, 프로필, 미확인

- **읽은 지식 파일:** 이 요청에는 고정된 지식 파일이 없습니다. 위 "직접 읽음" 목록이 전부입니다.
- **판정에 쓴 소비자 프로필:** work-gpt, windows-claude-code, linux-agent, l1-workspace-viewer.
- **미확인 (`NOT_RUN`):**
  - Linux LLM 실동작, 호스트 설치, Job, 운영 배포.
  - 사내 활성 스킬 버전, 그룹 히스토리 파일과 템플릿, 승인 writer.
  - Windows·Linux 호스트 G0~G4.
  - 설계 §6의 수락 시험 5개 전부.
  - Recovery r0015와 CL/PR r0001 본문(검색만 했고 읽지 않았습니다).
  - Updater r0005는 일부 줄만 확인했습니다.

## 6. 공통 지식 정정 제안 (GPT가 적용 여부를 결정)

1. 공통 규칙으로 "작업 키 조회 순서(Work ID, Jira, PR/CL, 이름 단서)와 교차 키 수렴"을 `l1-fix-workflow` 설계 규칙에 한 줄 추가하는 것을 제안합니다(B2).
2. Evidence 신뢰 상태 `AUTO_CANDIDATE`는 지식 후보의 입력이 될 수 없다는 규칙을 Updater 공통 규칙에 두는 것을 제안합니다(B1).
3. 리뷰 패키지에 "코드 수준 주장"이 있으면 해당 ZIP 또는 발췌를 포함하도록 요청 템플릿을 보완하는 것을 제안합니다. 이번에는 코드 주장 전부가 `UNVERIFIED_BY_REVIEWER`로 남았습니다.
