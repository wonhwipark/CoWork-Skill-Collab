---
schema: SKILL_COLLAB_REVIEW_RESULT_V1
review_id: "REQ-L1HUB-WINDOWS-OPENCODE-DELEGATION-R1-20261212|1|3645e22a34b98eb959050d42d8e191cfd6160b5668f13e808edc4487d9034c11|1"
responds_to_request_id: "REQ-L1HUB-WINDOWS-OPENCODE-DELEGATION-R1-20261212"
responds_to_request_revision: "1"
package_sha256: "3645e22a34b98eb959050d42d8e191cfd6160b5668f13e808edc4487d9034c11"
skill_id: "l1hub-cowork-setup"
run_policy_ref: "POLICY-STATIC-V1"
knowledge_refs: []
consumer_profiles: ["work-gpt", "windows-claude-code", "windows-opencode", "linux-agent"]
reviewer_os: WINDOWS
review_scope: CODE_REVIEW
test_policy: "STATIC_ONLY"
execution_status: COMPLETED
limitations: ["static review by an automatically started Claude Code process; no package code was executed", "knowledge files were delivered as the REQUEST pinned them; which parts were actually read is reported by the reviewer in the text", "reviewer host is Windows; Linux, in-house LLM and MCP behaviour are not verified by this review"]
---

# 리뷰 결과

# 독립 정적 리뷰 R1: Windows Claude Code–OpenCode 위임 r0001

- RID: REQ-L1HUB-WINDOWS-OPENCODE-DELEGATION-R1-20261212
- 판정: **CONDITIONAL.** BLOCKING 2건을 해소하기 전에는 승인·적용 단계로 진행하지 않는 것을 권고합니다. 최종 판정은 GPT가 합니다.
- 범위: 정적 리뷰만 했습니다. 실행, 설치, 설정 변경은 하지 않았습니다.
- 경로 표기: 대상 문서는 `evidence/L1Hub_..._Delegation_r0001...md`이고, 아래에서는 "대상 §n, 행 m"으로 인용합니다.

## 직접 읽은 범위와 한계

- 전체를 읽은 파일: `REVIEW_SCOPE.md`, `SOURCE_MANIFEST.json`, 대상 문서 전체(71행).
- 일부만 읽은 파일:
  - 아키텍처 HTML은 제목과 일부 절만 확인했습니다. 00, 01, 01A, 01B 제목과 00·01B의 요약 문구입니다. 긴 행은 grep에서 생략됐습니다.
  - r0011은 grep 결과 행만 확인했습니다. §0, §4, §6~§9, §10~§11 중 한도 전환·수동 경로·Linux 접수·승인 관련 행입니다. 전문은 읽지 않았습니다.
- AR01~AR10 표기는 HTML에서 grep으로 찾지 못했습니다. 아래 AR 매핑은 REQUEST의 정의와 제가 읽은 내용에 따른 판단입니다. HTML 안의 AR 번호와 일치하는지는 확인하지 못했습니다.

## BLOCKING

### B1. "Sonnet 직접 구현 금지"를 강제하는 결정적 장치와 시험이 없습니다 (AR07, AR08)

- **위치:** 대상 §2 행 25, §3 행 32, §6 T3·T5 (행 56, 58).
- **실패 조건:**
  - 금지는 프롬프트 규칙에 의존합니다. 행 32의 hook은 "필요 시"이고 "지원되는 제어"에 한정되며, 스스로 완전한 격리가 아니라고 인정합니다.
  - Sonnet이 `Edit`/`Write`로 직접 쓰거나, PowerShell로 파일을 쓰거나, OpenCode 실패 후 컨텍스트에서 "빠른 수정"을 하면 막을 장치가 없습니다.
  - T5는 "OpenCode 실패 시 자동 대체 0회"만 봅니다. Sonnet이 먼저 시도하는 위반이나 우회 경로를 부정 시험으로 요구하지 않습니다.
  - "직접 구현 0회"를 무엇으로 측정하는지도 없습니다(T3).
- **근거:** 대상 행 25, 32, 56, 58.
- **최소 수정:**
  - 실제 구현 위임 경로의 쓰기 차단을 필수 통제로 정합니다. 대상 저장소 쓰기 경로에 대한 Claude Code 도구의 `permissions.deny`와 PreToolUse hook을 쓰고, 쓰기 허용은 설계 문서·요청 파일 경로로 한정합니다.
  - 위 차단이 G0에서 실제로 동작함이 확인되지 않으면 해당 변경을 BLOCKED로 둡니다.
  - 측정 근거(hook 로그, 도구 호출 기록)를 T3의 "직접 구현 0회" 증거로 명시합니다.
  - 사용자 명시 승인 예외(행 25)를 쓸 때의 기록 방법을 정합니다. 승인 문구, Work/REV, 범위를 STATUS에 남기는 방식입니다.
- **검증:**
  - 합성 시험으로 허용 경로 밖에 대한 `Edit`/`Write`/PowerShell 쓰기가 거부되는지 봅니다.
  - OpenCode를 의도적으로 실패시킨 뒤 Sonnet이 대체 구현을 시도하는 시나리오를 넣습니다. 차단 로그가 남고 대상 파일 해시가 불변이면 PASS입니다.

### B2. OpenCode 자체의 권한 경계와 하위 프로세스 종료를 Windows 기준으로 정의하지 않았습니다 (AR07, AR06)

- **위치:** 대상 §4 행 37~40, §1 행 11.
- **실패 조건:**
  - 행 38은 "범위 외 경로, 환경 변수/인증 정보, 외부 네트워크는 기본 차단"이라고만 하고, 이를 OpenCode 어디서 어떻게 설정·검증하는지 없습니다.
  - OpenCode는 같은 Windows 사용자로 실행됩니다. Claude Code의 deny 규칙은 OpenCode에 적용되지 않습니다. OpenCode의 비대화형 실행에서 권한 요청이 자동 승인되는지, 거부되는지, 멈추는지는 설치 버전마다 다를 수 있고, 이 문서는 확인을 요구하지 않습니다.
  - 행 39의 "작업별 타임아웃"은 Windows에서 부모 종료가 자식(shell, node 등)을 종료하지 않아 고아 프로세스가 남고 파일 쓰기가 계속될 수 있습니다. 이 경우 "타임아웃 후 상태 확인"(행 40)이 경쟁 상태가 됩니다.
  - 요청 파일을 인자로 넘길 때 PowerShell/cmd 따옴표 처리와 경로 길이 문제도 정해져 있지 않습니다.
- **최소 수정:**
  - G0 산출물에 "OpenCode 유효 권한 설정 스냅샷"을 추가합니다. 최소한 external_directory, bash, webfetch, 파일 편집에 대한 deny/ask 결과와, 비대화형 모드에서 ask가 어떻게 처리되는지를 포함합니다.
  - 타임아웃 시 프로세스 트리 전체 종료(예: Job Object 또는 `taskkill /T`)와 종료 확인 후에만 diff를 판정한다는 절차를 넣습니다.
  - 요청은 파일로만 전달하고, 인자는 고정 실행기와 고정 옵션으로 제한합니다.
- **검증:**
  - 허용 목록 밖 경로 읽기·쓰기, 환경 변수 읽기, 외부 URL 접근을 시도하는 합성 요청이 모두 거부 또는 중단되는지 봅니다.
  - 의도적으로 느린 작업에서 타임아웃 후 잔존 프로세스가 0개인지 확인합니다.

## MAJOR

### M1. Windows 로컬 OpenCode 실행의 Work/REV·잠금·상태 소유권이 모호합니다 (AR04, AR03)

- **위치:** 대상 §4 행 39~40, §5 행 44.
- **내용:**
  - "기존 잠금/상태 기록 사용", "기존 발급 계약"이라고 하지만, 제가 확인한 r0011 행에서 접수 잠금과 상태 기록기는 Linux 쪽 공통 구조입니다. Windows 단독 작업에서 Work ID/REV를 누가 발급하고 중복 호출 방지 잠금을 어디에 두는지는 확인하지 못했습니다.
  - 행 40 "기존 작업 재개"는 같은 OpenCode 세션 ID를 이어받는 것인지, 새 호출인지 정의가 없어 행 25의 "무조건 재호출 금지"와 충돌할 수 있습니다.
- **수정:**
  - Windows 단독 Work의 ID 발급처, 잠금 위치, 실행 ID 기록 위치를 r0011의 어느 항목에 해당하는지 명시합니다. 없으면 새 구조를 만들지 말고 BLOCKED로 하고 GPT 판정을 받습니다.
  - "재개"의 정의, 재시도 상한, 재시도 전 확인 조건을 적습니다.
- **검증:** 같은 Work를 두 번 요청했을 때 OpenCode 실행이 1회만 일어나는지, 타임아웃 후 재개 시 실행 ID가 이어지는지 봅니다.

### M2. Windows 지속성 설계의 적용 범위와 기록 위치가 부족합니다 (AR05, AR10)

- **위치:** 대상 §3 행 29~33.
- **내용:**
  - L1Hub 루트 `CLAUDE.md`와 프로젝트 `.claude/settings.json`은 저장소에 커밋되면 공유 변경이 됩니다. PC별 값은 로컬 파일에 두라고 하지만 구체 파일(예: `CLAUDE.local.md`, `settings.local.json`)과 비커밋 확인 절차가 없습니다.
  - 이 프로젝트 설정은 L1Hub 하위에서 시작되는 모든 Claude Code 세션에 적용됩니다. "정식 독립 리뷰 경로에는 적용하지 않는다"(행 32)가 실제로 지켜지려면, 리뷰어 세션이 L1Hub 하위에서 시작되지 않는다는 조건이나 적용 제외 방법이 필요합니다.
  - T1은 "로드된 지침 확인"이라고만 하고 확인 방법이 없습니다.
- **수정:**
  - 공유 파일과 로컬 파일을 구분하고, 커밋·동기화 대상 여부를 변경 후보 표에 넣습니다.
  - 리뷰어와 watcher 세션의 작업 디렉터리가 L1Hub 밖임을 G0에서 확인하게 합니다.
  - T1 증거는 `/memory`, `/status`, `/hooks` 같은 실제 로드 목록으로 지정합니다.
- **검증:** 리뷰어 세션에서 위임 규칙이 로드되지 않는지, 일반 세션에서는 로드되는지 대조합니다.

### M3. 재부팅 후 상태 정리가 없습니다 (AR08)

- **위치:** 대상 T2 (행 55).
- **내용:**
  - T2는 새 세션에서 T1을 반복하는 것뿐입니다. 재부팅이나 크래시 직전의 실행 중 OpenCode 작업, 잠금 파일, 부분 변경이 있을 때의 처리를 다루지 않습니다.
  - SessionStart preflight(행 32)가 "읽기 전용"이면 잔존 잠금을 해제할 수 없으므로, 어떤 경우에 사람 판단으로 넘기는지 정의가 필요합니다.
- **수정:** SessionStart preflight가 미완료 Work, 잔존 잠금, 부분 diff를 보고만 하고 다음 한 행동을 제시한다는 규칙을 추가합니다.
- **검증:** 실행 중 상태에서 세션을 강제 종료한 뒤 새 세션에서 이를 보고하고 자동 재호출하지 않는지 봅니다.

### M4. 실패 이후의 정상 경로가 정의되지 않았습니다 (AR05, AR09)

- **위치:** 대상 §2 행 25, §3 행 29.
- **내용:**
  - 실패 시 "중단"만 있고, 사용자에게 무엇을 어떤 상태 코드로 보고하고 누가 다음 결정을 하는지가 없습니다. 예를 들어 사용자 승인 하에 Sonnet 직접 구현, 업무 GPT 수동 경로, OpenCode 재시도 중 하나를 고르는 분기입니다. 이 정의가 없으면 B1의 예외가 사실상 암묵적으로 열릴 수 있습니다.
- **수정:** `BLOCKED_OPENCODE_*` 같은 상태 이름과 사용자에게 줄 선택지 한 줄을 정합니다. 새 schema가 아니라 기존 STATUS 값 안에서 정합니다.

## MINOR

- **m1. 참조 링크가 정본 경로와 다릅니다.** 대상 §7(행 67)은 `L1Work/handoffs/...`를 가리킵니다. 요청의 정본은 `CoWork-Skill-Collab/collab/projects/.../`의 commit 9aa2357…, blob b61e19e…입니다. §7 링크는 `main` 기준으로 변할 수 있고 revision/hash 고정이 없습니다. 행 44가 요구한 "고정 revision"과 맞지 않습니다. r0011 §11도 같은 L1Work 경로를 쓰므로 둘 다 유효한 사본일 수 있습니다. 어느 쪽이 정본인지 GPT가 정리하기 바랍니다.
- **m2. 토큰 비교(T7)의 표본이 약합니다.** 합성 과제 1건이면 편차가 큽니다. 최소 반복 횟수를 두고, 위임 오버헤드(지시서 작성, diff 검토 토큰)를 Sonnet 측 비용에 포함해 기록하기 바랍니다. 절감률 보장 금지는 이미 적절합니다.
- **m3. 롤백(T8)의 대상이 불완전합니다.**
  - 변경 후보 목록에 바로가기, wrapper, hook 스크립트, 스킬 연결을 모두 넣고 각각의 원본 해시와 백업 위치를 요구하기 바랍니다.
  - OpenCode가 대상 저장소에 만든 변경의 되돌림 방법(`git reset` 금지, 행 40)도 정해야 합니다. 예를 들어 사용자 승인 후 reverse patch를 쓰는 방식입니다.
- **m4. 혼합 변경(T6)의 파일 소유권 분리 기준이 없습니다.** Windows 영역과 Linux 영역이 겹칠 때 누가 우선하는지, 인터페이스 변경 시 선후행 순서를 어디에 기록하는지를 Work 상세에 넣기 바랍니다.
- **m5. 외부 provider 승인 확인의 증거 형식이 없습니다.** G0(행 11)에서 어떤 근거로 "데이터 처리 허용"을 확인하는지 적어야 합니다. 예: 승인 문서 ID. 비밀 값은 제외합니다.

## AR 적용 판단

| AR | 판단 |
|---|---|
| AR01 운영 구조 | 대체로 부합합니다. 기본 Manual과 GPT 수동 경로를 유지합니다(행 25, 44). |
| AR02 책임 | 라우팅 표는 명확합니다. 실패 후 분기는 M4 참조. |
| AR03 재사용 | 새 schema/watcher 금지(행 44)는 적절합니다. 다만 M1처럼 Windows 쪽 재사용 대상이 불명확합니다. |
| AR04 데이터 소유권 | 회사 제한 자료 반출 금지(행 46)는 좋습니다. Windows 실행 상태의 소유처는 M1 참조. |
| AR05 Manual/Automation | 자동 연결 미검증이면 수동 유지(행 13, 44). 적절합니다. |
| AR06 인터페이스 | OpenCode CLI 구문을 G0에서 확정하고 V1/V2를 혼용하지 않는 점은 좋습니다. 하위 프로세스 처리는 B2 참조. |
| AR07 권한 | 핵심 gap은 B1·B2입니다. |
| AR08 회귀 | T1~T8 구조는 좋습니다. 부정 시험과 재부팅 잔존 상태는 B1·M3 참조. |
| AR09 완료 | "문서만으로 성공 선언 금지"(행 63)는 적절합니다. |
| AR10 변경 파급 | 공유 파일과 로컬 파일 구분, 리뷰어 격리는 M2 참조. |
| 비관련 N/A | Viewer UI 세부, Linux 게시 도구 내부는 이번 범위가 아닙니다. |

## 확인한 점

- 기존 승인, 보호 signer, READY, 중복 정책을 변경하지 않는다는 문구는 대상 행 3, 25, 32, 44, 63에서 확인했습니다.
- 정식 독립 리뷰, 보호 signer, watcher를 구현 위임 경로와 분리한다는 방침은 적절합니다. 다만 M2의 실제 격리 확인이 필요합니다.

## 마무리 섹션

### 실제로 읽은 지식 파일
- 이번 REQUEST에 고정된 지식 파일은 없었습니다.
- 읽은 파일: `__SKILL_COLLAB_CONTEXT__/FILE_INDEX.txt`, `REVIEW_SCOPE.md`, `SOURCE_MANIFEST.json`, 대상 문서(전체), 아키텍처 HTML(제목·일부 절만), r0011(grep 행만).

### 판단 기준 소비자 프로필
- `windows-claude-code`: 주 대상입니다.
- `windows-opencode`: 위임 계약 관점에서 판단했습니다.
- `work-gpt`: 수동 경로와 한도 전환 보존 여부만 판단했습니다.
- `linux-agent`: T4와 연동 문구만 판단했습니다. 동작은 검증하지 않았습니다.

### 검증하지 못한 것
- OpenCode의 실제 CLI 옵션, 비대화형 권한 처리, 프로세스 종료 동작은 확인하지 못했습니다.
- Claude Code의 hook/permission 동작, `CLAUDE.md` 로드 우선순위, Windows 쉘 동작도 확인하지 못했습니다.
- r0011 전문, 특히 Windows 단독 Work의 ID 발급·잠금 규칙은 확인하지 못했습니다.
- 아키텍처 HTML의 AR 번호 체계와 긴 행 내용은 확인하지 못했습니다.
- Linux, 사내 LLM, MCP 동작은 확인하지 못했습니다. Windows 정적 읽기로는 검증되지 않습니다.
- 대상 문서의 SHA-256은 제가 계산하지 않았습니다. 요청값과 크기(9946 bytes)가 일치하는지만 인덱스로 확인했습니다.

### 공통 지식에 대한 수정 제안 (적용 여부는 GPT가 결정)
1. 위임 분리형 설계에서는 "직접 구현 금지"를 프롬프트 규칙이 아니라 도구 권한 차단과 측정 가능한 증거로 요구한다는 기준을 추가하기를 제안합니다.
2. Windows에서 하위 프로세스를 쓰는 위임 설계에는 프로세스 트리 종료와 인자 전달 방식을 필수 항목으로 넣기를 제안합니다.
3. 프로젝트 수준 Claude Code 설정을 추가할 때는 공유 범위, 로컬 파일 구분, 독립 리뷰 세션 격리를 변경 파급 점검 항목으로 넣기를 제안합니다.
4. 아키텍처 정본의 저장소 경로(CoWork-Skill-Collab 대 L1Work)를 하나로 정리하고, 참조 링크는 commit 또는 hash로 고정하기를 제안합니다.
