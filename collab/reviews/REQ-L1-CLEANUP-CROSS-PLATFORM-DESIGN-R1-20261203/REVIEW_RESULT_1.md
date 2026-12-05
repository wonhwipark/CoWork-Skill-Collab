---
schema: SKILL_COLLAB_REVIEW_RESULT_V1
review_id: "REQ-L1-CLEANUP-CROSS-PLATFORM-DESIGN-R1-20261203|1|45c45bc8e07ee3fe207311ad8f6507d3d06ac149f8e4d4f4b61cb7471880fca5|1"
responds_to_request_id: "REQ-L1-CLEANUP-CROSS-PLATFORM-DESIGN-R1-20261203"
responds_to_request_revision: "1"
package_sha256: "45c45bc8e07ee3fe207311ad8f6507d3d06ac149f8e4d4f4b61cb7471880fca5"
skill_id: "l1-cleanup"
run_policy_ref: "POLICY-STATIC-V1"
knowledge_refs: []
consumer_profiles: ["l1-cleanup", "skill-updater"]
reviewer_os: WINDOWS
review_scope: CODE_REVIEW
test_policy: "STATIC_ONLY"
execution_status: COMPLETED
limitations: ["static review by an automatically started Claude Code process; no package code was executed", "knowledge files were delivered as the REQUEST pinned them; which parts were actually read is reported by the reviewer in the text", "reviewer host is Windows; Linux, in-house LLM and MCP behaviour are not verified by this review"]
---

# 리뷰 결과

# L1 Cleanup 개선 설계 r0001: 독립 정적 리뷰 (REQ-L1-CLEANUP-CROSS-PLATFORM-DESIGN-R1)

**최종 판정: ACCEPT_WITH_CORRECTIONS.** 이는 설계 방향에 대한 판정입니다. 구현, 배포, 실환경 동작에 대한 판정이 아닙니다.

## 0. 읽은 범위와 한계

- **직접 읽은 파일**
  - `L1_CLEANUP_OPERATING_CONCEPT_AND_IMPROVEMENT_DESIGN_r0001_20261203_KST.md` 전체
  - `SOURCE_MANIFEST.json`
  - `evidence/L1_CLEANUP_CROSS_PLATFORM_INTEGRATION_ONESHOT_r0002_20261202_KST.md` 전체
- **원본 ZIP은 읽지 못했습니다.** `evidence/l1-cleanup_v0_13_7_1120.zip`(216,672 B)은 압축된 바이너리입니다. 이 세션의 읽기 전용 도구로는 내부 `scripts/l1_cleanup.py`, `SKILL.md`, `ide_cleanup.py` 등을 정적으로 볼 수 없었습니다.
- **그래서 (1)과 (2)는 설계서가 원본에 대해 하는 주장을 검증하지 못했습니다.** 설계서가 인용한 `L1~4194~4211`, `default_roots`, `scan_general_cleaner` 같은 내용은 모두 "패키지 주장"입니다.
- **r0002에 포함된 Base64 후보 ZIP(5,561 B)도 디코드·열람하지 못했습니다.** `environment_audit.py`의 코드 품질은 평가하지 않았습니다.
- **아키텍처 HTML은 AR01~AR10 항목을 확인하지 못했습니다.** 이 파일은 긴 한 줄 형식이라 도구가 본문을 보여 주지 않았고, "AR01"~"AR10" 문자열 검색은 일치가 없었습니다. 그래서 AR 항목별 평가는 하지 않았습니다. 이는 "AR 항목 일부 미확인"으로 기록해 주세요.
- 모든 PASS 서술(12/12 등)은 패키지의 보고일 뿐이며, 제가 실행한 결과가 아닙니다.

## 1. BLOCKING

BLOCKING은 없습니다. 설계서는 구현 전 단계이며 실행·삭제·배포를 요구하지 않습니다. 다만 아래 MAJOR 항목은 G1 착수 전에 설계서에 반영해야 합니다.

## 2. MAJOR

### M1. 원본 기본 audit의 누락 원인이 가설 상태입니다 (질문 1)
- **위치:** 설계서 §1 "설치본 및 미삭제의 직접 원인·실제 용량은 미확인", r0002 "원본 ZIP … 직접 추출 확인".
- **실패 조건:** 누락 원인이 "audit 분기가 `environment_audit`를 호출하지 않는다"인지, 기존 `ide-audit`/`opencode-audit`가 이미 있는데 라우팅만 문제인지 구분되지 않았습니다. 그러면 새 모듈이 기존 기능과 중복되어, 설계서가 스스로 금지한 "REUSE→CONNECT→gap만 EXTEND" 원칙을 어길 수 있습니다.
- **증거:** 설계서 §1 표는 기존 `ide-audit`, `opencode-audit`, `opencode-db-audit`가 있다고 쓰면서 "별도 진단 미연결 여부 확인"만 요구합니다. r0002의 후보는 "읽기 전용 후보 인벤토리"이며 삭제 계획 엔진이 아닙니다.
- **수정:** G0 산출물에 "기존 명령 ↔ 누락 항목" 매핑표를 필수로 넣어 주세요. 각 영역(로그, OpenCode, VS Code, 스킬)마다 기존 명령이 이미 찾는 것, 못 찾는 것, 못 찾는 이유(미연결/경로 미포함/필터)를 적고, `environment_audit.py`가 기존 `ide_*`와 겹치는 부분은 호출로 대체하게 합니다.
- **수락시험:** 기존 명령으로 이미 도달 가능한 경로를 `environment_audit`가 독자 스캔하지 않는다는 합성 테스트를 추가해 주세요(T01 확장).

### M2. 후보 발견에서 실제 삭제·free delta까지 연결되는 계약이 비어 있습니다 (질문 4)
- **위치:** 설계서 §4, §5 G2, r0002 3~4항.
- **실패 조건:** r0002는 "후보 인벤토리는 계획 엔진이 아니다"라고 하면서 "실제 후보 삭제 기능까지 구현"을 요구합니다. 인벤토리 항목에서 기존 `quarantine`/`purge`가 받는 plan 스키마로 가는 변환 계약이 어디에도 없습니다. 변환이 느슨하면 REVIEW_REQUIRED 항목이 승인 없이 plan에 섞일 수 있습니다.
- **반례:** 스킬 폴더 `x/tmp_build/`에 `cache.tmp` 하나와 사용자의 `notes.md` 하나가 같이 있으면, 폴더 단위 후보로 올라가는 경로가 생길 수 있습니다. 설계서는 "통째 삭제 금지"라고 쓰지만 이를 강제하는 단계가 정의되지 않았습니다.
- **수정:**
  - 상태 → 허용 동작 표를 명시해 주세요. 예: SAFE_CANDIDATE만 plan 변환 가능, REVIEW_REQUIRED는 사용자의 항목별 명시 승인 후에만.
  - plan은 파일 단위 목록으로 고정하고, 디렉터리 단위 후보에는 "하위 전체가 후보 상태"일 때만 허용하는 규칙을 넣어 주세요.
- **수락시험:** T03에 "보호 파일 1개 + 임시 파일 N개" 폴더를 넣어, 보호 파일은 그대로 남고 임시 파일만 후보가 되는지 확인해 주세요.

### M3. 실효성(free bytes) 측정이 운영 가능한 형태로 정의되지 않았습니다 (질문 4)
- **위치:** 설계서 §4 "볼륨별 before/after free bytes", T10.
- **실패 조건:** 휴지통, 격리 폴더 이동, 압축 파일 시스템, 다른 프로세스의 쓰기 때문에 delta가 음수이거나 0이 될 수 있습니다. 이때 "실패/성공" 판정 기준이 없습니다. 또 격리(quarantine)만 한 경우를 "확보 0"으로 보고하는 규칙은 있지만, purge 후 측정은 별도 시점이라는 점이 빠져 있습니다.
- **수정:**
  - 상태 3종(`EST_RECLAIM`, `QUARANTINED_BYTES`, `MEASURED_FREED`)을 분리하고, 측정은 purge 완료 후 한 번 더 하도록 명시해 주세요.
  - 측정 불가나 외부 쓰기가 감지되면 "UNKNOWN"으로 표시합니다.
  - Windows는 할당 크기(클러스터), Linux는 `st_blocks` 기준임을 명시해 주세요. 설계서는 "allocated bytes(지원 여부)"라고만 썼습니다.
- **수락시험:** 합성 볼륨 대신 모의 free-bytes 함수를 주입해 delta가 음수·0·양수인 세 경우의 보고 문구를 확인해 주세요(T10).

### M4. 재귀 탐색의 경계 방어가 요구사항 나열에 그치고 순서가 없습니다 (질문 3)
- **위치:** 설계서 §3 하단 단락, T04.
- **실패 조건:** Windows junction/reparse, Linux symlink/mount, 하드링크가 한 문장에 나열되어 있어 "재귀 시 무엇을 따라가지 않는가"가 정해지지 않았습니다. 재귀가 링크를 따라가면 보호 영역(Work/Knowledge/Evidence, 다른 스킬 root)으로 탈출합니다.
- **수정:** 규칙을 고정해 주세요.
  - 재귀는 링크, junction, reparse point를 따라가지 않고 항목으로만 기록합니다.
  - 각 항목은 `realpath`가 root 하위인지 확인합니다.
  - mount 경계와 다른 볼륨은 넘지 않습니다.
  - 삭제 직전에 `lstat` 기준 identity를 재검증합니다.
  - Windows는 대소문자 정규화를 합니다.
- **수락시험:** T04에서 root 밖을 가리키는 링크가 후보나 plan에 절대 들어가지 않는지, 링크 안의 파일 크기가 합계에 들어가지 않는지 확인해 주세요.

### M5. 승인과 실행 사이 재검증 계약이 구체적이지 않습니다 (질문 4, 5)
- **위치:** 설계서 §4 "실행 직전 … 재검증", T05, T08.
- **실패 조건:** 재검증 항목은 나열되었지만 "무엇이 하나라도 달라지면 어떻게 되는가"가 빠져 있습니다. 부분 불일치 시 해당 항목만 skip인지 plan 전체 무효인지 불명확합니다.
- **수정:** 항목 단위 fail-closed(불일치 항목은 skip하고 사유 기록, 나머지는 계속)와 plan 단위 만료(유효기간이 지나면 전체 무효)를 분리해 명시해 주세요.
- **수락시험:** 승인 후 파일을 수정, 교체, 락 점유한 세 경우에 해당 항목만 skip되고 나머지는 처리되는지 확인해 주세요.

## 3. MINOR

- **m1.** 설계서 §1은 `scheduled-clean`과 기존 정책 불변을 선언하지만, `environment_audit.run_from_existing`을 `audit` 분기에 붙이면 `scheduled-clean`이 내부적으로 `audit`를 호출하는 경로가 있는지 확인해야 합니다(r0002 2항). `scheduled-clean`이 `audit`를 호출한다면 예약 실행에서 범위가 넓어집니다. T11에 "scheduled-clean 출력이 변경 전후 동일" 시험을 넣어 주세요.
- **m2.** "30일·이전 버전 2개 보존"이 현행 정책인지 제안인지 §3에서 이미 구분해 두었습니다. 구현 시에는 기본값으로 하드코딩하지 말고 정책 파일 값을 우선하도록 해 주세요.
- **m3.** r0002의 "등록 policy를 읽기 전에 탐색하던 결함 수정"은 후보 코드의 결함 수정입니다. 원본 결함으로 오해하지 않도록 설계서 §1에서 구분해 주세요.
- **m4.** 보고에 경로가 들어갈 때 사용자명 등 민감 경로가 HTML/JSON에 평문으로 남습니다. §4는 "외부 게시 금지"만 말하므로 로컬 보고서 마스킹 여부도 정해 주세요.
- **m5.** KPI "오탐/누락"은 측정 방법(누가 정답을 정하는가)이 없습니다.
- **m6.** G5의 "원격 readback"은 배포 단계 검증이므로 이번 리뷰나 승인과 분리해서 표기해 주세요(설계서는 이미 별도 승인을 명시했습니다).

## 4. 질문별 평가 요약

| # | 평가 | 근거 |
|---|---|---|
| 1 | 미검증. 가설 자체는 합리적이나 원본 대조 필요 | M1, 원본 ZIP 미열람 |
| 2 | 방향은 타당(REUSE→CONNECT→EXTEND). 후보 적합성은 코드 미열람으로 미검증 | M1 |
| 3 | 요구는 충분하나 규칙으로 고정되지 않음 | M4 |
| 4 | 연결 계약과 측정 정의 부족 | M2, M3, M5 |
| 5 | DB 보호(직접 삭제 금지, 백업/검증)와 예약 불변 선언은 적절. 예약 경로 회귀 시험 필요 | m1, T11 |
| 6 | G0~G5 순서는 타당. G0에 매핑표 산출물을 추가하면 충분 | M1 |
| 7 | 데이터 소유와 책임 분리(업무 Work/Knowledge 보호, 업무 스킬에 CoWork 의존성 주입 금지)는 적절. AR 항목별 평가는 미확인 | §0 |

## 5. 마지막 섹션

### 실제로 읽은 knowledge 파일
- 이 요청에는 고정된 knowledge 파일이 없었습니다(none pinned). 읽은 것은 위 §0의 패키지 파일 3개와 `FILE_INDEX.txt`입니다.

### 판단 기준으로 삼은 consumer profile
- `l1-cleanup`, `skill-updater`
- `skill-updater` 관점에서 확인한 것은 설계서 §5 마지막 단락의 "활성/rollback 정보가 기존 인터페이스로 입증 불가할 때만 검토"라는 범위 제한이 적절한지입니다. 실제 인터페이스는 확인하지 못했습니다.

### 검증하지 못한 것
- 원본 ZIP 내부의 모든 코드와 `SKILL.md`(바이너리라 정적으로 읽지 못함)
- 후보 `environment_audit.py`와 그 테스트(Base64 디코드·열람 안 함)
- 아키텍처 HTML의 AR01~AR10 항목
- Windows/Linux 실환경 동작, 실제 삭제, free delta, 기존 전체 회귀, 12/12 PASS 보고
- in-house LLM 또는 MCP 동작
- `scheduled-clean`이 `audit`를 내부 호출하는지(m1)

### 공통 knowledge에 대한 정정 제안 (적용 여부는 GPT 결정)
1. 리뷰 패키지에 ZIP만 있고 추출본이 없으면 정적 리뷰의 코드 질문(질문 1, 2)에는 답할 수 없습니다. 의뢰 시 핵심 파일(`scripts/l1_cleanup.py`의 해당 범위, `SKILL.md`, `PACKAGE_MANIFEST.json`)을 평문으로 별도 동봉하는 규칙을 권합니다.
2. 아키텍처 HTML이 긴 한 줄 형식이면 검색 도구로 읽을 수 없습니다. 절 단위 줄바꿈이나 별도 `AR_INDEX` 발췌를 같이 제공해 주세요.
3. "인벤토리 → 실행 plan" 변환 계약(상태별 허용 동작 표)을 정리 계열 스킬 공통 설계 항목으로 두는 것을 권합니다.
4. 확보량을 `EST_RECLAIM` / `QUARANTINED_BYTES` / `MEASURED_FREED`로 분리하는 용어를 공통 보고 규칙으로 정하면 좋습니다.
