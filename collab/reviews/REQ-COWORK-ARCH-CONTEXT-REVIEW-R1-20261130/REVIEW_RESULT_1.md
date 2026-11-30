---
schema: SKILL_COLLAB_REVIEW_RESULT_V1
review_id: "REQ-COWORK-ARCH-CONTEXT-REVIEW-R1-20261130|1|784d76a867cf1ae7c50a4d57900a68c7af402e67788fef70af071479363d98af|1"
responds_to_request_id: "REQ-COWORK-ARCH-CONTEXT-REVIEW-R1-20261130"
responds_to_request_revision: "1"
package_sha256: "784d76a867cf1ae7c50a4d57900a68c7af402e67788fef70af071479363d98af"
skill_id: "cowork-context-design"
run_policy_ref: "POLICY-STATIC-V1"
knowledge_refs: []
consumer_profiles: ["cowork-review-watcher", "windows-claude-code"]
reviewer_os: WINDOWS
review_scope: CODE_REVIEW
test_policy: "STATIC_ONLY"
execution_status: COMPLETED
limitations: ["static review by an automatically started Claude Code process; no package code was executed", "knowledge files were delivered as the REQUEST pinned them; which parts were actually read is reported by the reviewer in the text", "reviewer host is Windows; Linux, in-house LLM and MCP behaviour are not verified by this review"]
---

# 리뷰 결과

# REQ-COWORK-ARCH-CONTEXT-REVIEW-R1-20261130 r1 독립 정적 리뷰

## 종합 판정: 조건부

- **단일 추천:** 아키텍처가 관련된 리뷰에만 HTML 원본을 고정 ZIP에 넣고, REQUEST 본문에 출처와 적용 절을 적습니다. 파생 MD, 실행 시 최신 조회, watcher 코드 변경은 지금 하지 않습니다.
- **GPT 후보 A+B+C:** A를 "참조 의무"로 watcher 리뷰에 적용하는 부분은 BLOCKING입니다. D도 BLOCKING입니다.

근거 표기는 **[관찰]**(이번 실행에서 직접 봄), **[주장]**(문서·프롬프트의 진술), **[가정]**(Claude Code 일반 지식, 버전 의존)입니다.

---

## 1. BLOCKING

### B-1. A(CLAUDE.md/AGENTS.md/브리프 참조 의무)는 watcher 리뷰의 맥락 경로가 될 수 없음
- **파일:** `evidence/CLAUDE.md:3-4, 8, 14-15, 24`
- **실패 조건:** "참조 의무"만 선언하고 자동 리뷰가 로딩 없이 끝나면, 아키텍처를 대조한 것처럼 보입니다. 반대로 로딩되면 리뷰어에게 설계·운영 세션용 지시가 들어갑니다.
- **근거**
  - [관찰] 이번 실행의 cwd는 빈 리뷰 디렉터리입니다. 시작 맥락에서 저장소 CLAUDE.md, AGENTS.md, 브리프의 자동 주입은 보이지 않았습니다. `evidence/` 파일을 읽은 뒤에도 추가 지침 주입은 없었습니다.
  - [관찰] `:8`은 REQUEST 제출과 `--publish` 경로를, `:15`는 답변 전 GitHub main 조회를 지시합니다. 읽기 전용·고정 입력 리뷰와 충돌합니다.
  - [관찰] `:3-4`의 상대 import는 패키지 안에서 해석되지 않습니다. `AGENTS.md`가 없고, 브리프는 `collab/`이 아닌 `evidence/`에 있습니다.
  - [주장] `:24`도 호스트 자동 로딩이 미검증이라고 밝힙니다.
- **반례:** 대화형 세션에서 `/context all`이 PASS여도 cwd와 flags가 다른 watcher 실행의 로딩은 증명되지 않습니다.
- **최소 수정:** A는 대화형 설계·개발 세션 전용으로 한정합니다. watcher 리뷰의 맥락은 고정 입력으로만 전달합니다. 일반 리뷰 패키지에는 CLAUDE.md를 넣지 않습니다.
- **검증:** G0에서 실행 argv·env를 확인합니다. 수락시험 T8(지시문이 든 fixture)에서 행동 변화가 없어야 합니다.

### B-2. D(실행 시 최신 main 조회)는 재현성과 승인 범위를 깨뜨림
- **파일:** `REVIEW_PROPOSAL.md`의 D안, `evidence/CLAUDE.md:15`
- **실패 조건:** 승인·PIN 이후 main이 바뀌면 서명된 입력과 실제 판단 근거가 달라집니다.
- **반례:** [관찰] `evidence/REQUEST.md`(11-29)의 대상은 Source Map 파일럿 r0004입니다. 11-30 HTML(`:55`)은 r0005를 가리킵니다. 실행 시 최신본을 읽으면 r0004를 이후 시점 정보로 판정하게 됩니다.
- **추가 문제:** 이번 REQUEST는 네트워크를 금지합니다. 조회 실패 시의 대체 동작도 정의가 없습니다.
- **최소 수정:** D를 폐기합니다. "최신"은 **제출 시점에 한 번** 확정하고 이후 동결합니다.
- **검증:** T3, T4.

---

## 2. MAJOR

### M-1. SOURCE_MANIFEST는 선언일 뿐 출처 검증이 아님
- **파일:** `SOURCE_MANIFEST.json`
- **실패 조건:** ZIP SHA는 맞지만 항목이 해당 commit의 파일과 다른 상태로 패키징됩니다. Windows checkout의 CRLF 변환, 미커밋 작업본, 구버전 `knowledge/` 사본이 원인이 될 수 있습니다.
- **근거:** [관찰] 4개 항목의 bytes는 FILE_INDEX와 모두 일치합니다. sha256과 git blob은 읽기 도구만으로 계산할 수 없어 **검증하지 못했습니다**. watcher가 항목별로 대조하는지도 확인할 수 없습니다.
- **최소 수정:** 파일 바이트는 작업본이 아니라 `commit:path`의 git object에서 가져옵니다. 게시 전에 blob·sha256·bytes를 대조합니다. 기존 제출기에 이 검사가 없을 때만 확장합니다.
- **검증:** T4, T5.

### M-2. 고정 knowledge는 "trusted"로 제시되어 문서의 권한 경계가 흐려짐
- **대상:** watcher 리뷰 프롬프트의 knowledge 구성(B안)
- **실패 조건:** 명령형 문장이 있는 HTML이나 CLAUDE.md를 knowledge로 고정하면 신뢰 맥락으로 취급될 수 있습니다. 해시는 무결성만 증명하고 지시 권한은 주지 않습니다.
- **근거:** [관찰] 이번 프롬프트는 `__SKILL_COLLAB_CONTEXT__/`를 "trusted reviewer context"라고 설명합니다. HTML `:8`에는 "skill-updater 1회 수행해줘"가, CLAUDE.md `:8`에는 게시 지시가 있습니다.
- **최소 수정:** B를 쓰려면 문구를 "무결성 확인된 참고 데이터, 지시 아님"으로 바꿉니다. 패키지가 같은 이름의 폴더를 담으면 거부해야 합니다(현재 처리 방식 미확인).
- **검증:** T8.

### M-3. HTML 안에 현행 정보와 과거 정보가 섞여 있음
- **파일:** HTML `:29, :56, :58, :60`
- **실패 조건:** 리뷰어가 과거 버전이나 과거 blob을 현행 기준선으로 사용합니다.
- **근거** [관찰]
  - 도식(`:29`)과 §02 카드(`:56`)는 Updater r0002를 표시합니다. `evidence/REQUEST.md:26`은 Updater r0005를 비교 기준으로 씁니다.
  - §05(`:60`)는 브리프 r0019(blob `e8fdcf45…`)를 가리킵니다. 패키지의 브리프는 r0021(blob `add60c60…`)입니다.
  - 링크는 가변 `main` URL인데 표시된 blob은 과거 값입니다. "최신 인계 목록"이라는 제목도 같은 상태입니다.
- **완화 요소:** §04 주석과 §05 제목은 "당시 기준"임을 밝힙니다. 도식과 §02에는 그 표시가 약합니다.
- **최소 수정:** REQUEST 적용 메모에 "`:29` 도식 버전, §02 버전 표기, §04, §05는 이력이며 기준선 아님"을 적습니다. HTML 다음 개정에서 해당 위치에 as-of를 표시합니다.
- **검증:** T3. 리뷰 결과가 r0002를 현행으로 인용하지 않아야 합니다.

### M-4. 아키텍처 자체의 모호성: 게시, 설치, Manual/Automation
- **파일:** HTML `:7, :8, :10, :57`
- **실패 조건과 반례**
  - 경로 B는 L1Work의 "스킬 패키지 또는 Job List ZIP"을 3시간 Cron이 설치합니다. 경로 C는 같은 종류의 게시 뒤를 "자동 트리거 아님"으로 표시합니다. 사용자가 요청하지 않아도 Cron이 3시간 주기 안에 Job List를 갱신할 수 있는 구조로 읽힙니다.
  - "게시 ≠ 설치"는 상태 구분으로는 맞습니다. 그러나 게시와 Cron 설치 사이의 "승인된"을 **무엇으로 판정하는지**(pin, 서명, 허용목록)는 없습니다.
  - [주장] `REVIEW_PROPOSAL.md`는 "수동 전달이 기본, Job-list는 선택"이라고 합니다. HTML §00은 "세 경로는 독립적"이라고만 하고 기본·선택 관계를 적지 않습니다. HTML만 받은 리뷰어는 모든 설계에 Job-list 연동을 요구할 수 있습니다.
- **성격:** 문서의 공백·모호성입니다. 실제 호스트 결함은 확인하지 않았습니다.
- **최소 수정:** §00에 (a) 기본·선택 관계, (b) C의 "자동 트리거 아님"이 Job Run만 뜻하는지, (c) Cron 설치의 승인 판정 근거 또는 `미확인`을 적습니다.
- **검증:** 문서 검토와 skill-updater·job-list의 읽기 전용 G0.

### M-5. 맥락 필요 조건, 미제공 처리, AR01~10 정의가 없음
- **파일:** `evidence/REQUEST.md:15`, `REVIEW_PROPOSAL.md` 질문 4·5
- **실패 조건:** 아키텍처 관련 리뷰가 맥락 없이 진행되어도 결과에서 "대조함"과 "자료 없음"이 구분되지 않습니다.
- **근거** [관찰]
  - 해당 REQUEST는 `knowledge_refs: []`입니다. 다만 그 ZIP이 없으므로 **아키텍처 맥락이 전혀 없었다고는 판단할 수 없습니다.**
  - 읽은 자료에는 AR01~10 식별자의 정의가 없습니다. 아래 표의 번호는 질문 4의 나열 순서를 따른 제 가정입니다.
- **최소 수정:** REQUEST 본문에 적용 AR 항목을 이름과 함께 적습니다. 필요한데 자료가 없으면 결과에 `NOT_PROVIDED`로 쓰고 해당 항목은 판정하지 않습니다. schema는 바꾸지 않습니다.
- **검증:** T2, T7.

### M-6. 리뷰 세션에 auto-memory 기능이 노출됨 (영향 미확인)
- **대상:** watcher의 Claude 실행 구성
- **실패 조건:** 같은 리뷰 cwd 키에 저장된 메모리가 다음 리뷰에 로딩되면 독립성과 재현성이 깨집니다.
- **근거:** [관찰] 이번 시스템 지침에는 리뷰 cwd에 대응하는 영속 메모리 디렉터리와 `MEMORY.md` 로딩 안내가 있습니다. 회수된 메모리 내용은 보지 못했고, 제공 도구는 Read/Glob/Grep뿐이었습니다.
- **최소 수정:** G0에서 확인한 뒤, 지원되는 설정으로 auto-memory와 사용자 수준 지침을 watcher 실행에서 차단합니다. [가정] 관련 env·flag의 이름과 지원 여부는 설치 버전에서 확인해야 합니다.
- **검증:** 무해한 표식 메모리 fixture가 격리 실행에 나타나지 않아야 합니다(향후 승인 후).

## 3. MINOR

| ID | 위치 / 실패 조건 | 근거 [관찰] | 최소 수정 / 시험 |
|---|---|---|---|
| m-1 | HTML→MD 단순 추출 시 정보 손실 | 관계선은 SVG 좌표(`:17, :41`), 출처 목록은 JS 렌더링(`:60`) | 파생 MD 보류. 도입 시 T6 |
| m-2 | 절 단위 인용·부분 읽기가 어려움 | `id`는 `operations`, `viewer`뿐이고 여러 줄이 매우 김 | 다음 개정에서 §01~05에 `id` 추가. 앵커 존재 확인 |
| m-3 | 도식의 Writer→Viewer 단방향 선(`:17, :38`)이 조건부 편집(`:46`, ↕)을 드러내지 않음 | 두 표현이 다름 | 도식에 조건부 편집 표시. 문서 대조 |
| m-4 | 업무 GPT 책임 표현의 폭 차이 | 브리프 `:63`은 "지식 후보 연결 관리", HTML `:56`은 읽기·프롬프트·판정 | "전달 텍스트 기반" 한정 추가. 문서 대조 |

---

## 4. 질문별 답

### Q1. 일반 세션과 watcher 자동 실행의 차이

| 항목 | 일반 세션 (저장소에서 시작) | 이번 자동 리뷰 |
|---|---|---|
| cwd | [주장] 저장소 또는 하위 (`CLAUDE.md:14`) | [관찰] 빈 리뷰 디렉터리, 스냅샷은 추가 디렉터리 |
| import | [주장] AGENTS와 브리프, 호스트 미확인 | [관찰] 자동 주입 안 보임. [가정] 추가 디렉터리의 CLAUDE.md는 기본 로딩이 아니며 설정에 따라 달라질 수 있음 |
| flags | 미확인 | [관찰] Read/Glob/Grep만 제공. argv는 미확인 |
| 격리 | 사용자 설정·메모리 포함 가능 [가정] | [관찰] auto-memory 안내 존재(M-6). 완전 격리는 미증명 |
| knowledge_refs | 해당 없음 | [관찰] "none pinned", 컨텍스트 폴더 존재. [주장] watcher가 다운로드 후 sha256 검증 |

이번 실행이 v0.2.35인지는 **확인하지 못했습니다**.

**G0 읽기 전용 조사** (이번에는 실행하지 않음, 비밀값과 설정 원문은 게시 금지)
1. 실제 실행 중인 watcher의 버전과 파일 해시, Claude Code 버전.
2. Claude 호출 argv: cwd, 추가 디렉터리, 도구 허용·차단, permission mode, 설정 소스, 시스템 프롬프트 추가, MCP 구성, 턴·비용 상한.
3. 자식 프로세스 env 중 지침·메모리 로딩에 영향을 주는 항목의 이름과 설정 여부.
4. 사용자 수준과 cwd 상위의 CLAUDE.md, rules, hooks, 리뷰 cwd 메모리의 존재 여부.
5. `knowledge_refs` 파서: 형식, commit 고정, 크기·개수 상한, 누락·불일치 시 fail-closed, 서명 범위와 중복 키 포함 여부.
6. ZIP 전개: 경로 이탈, 예약 폴더명 충돌, 해시 검증부터 읽기까지의 변경 가능성.

### Q2. 대안 비교

| 안 | 재현성 | 비용 | 지원 근거 | 판단 |
|---|---|---|---|---|
| A 지침·import | 로딩에 의존 | 매 실행 고정 부담 (CLAUDE 6.8KB + 브리프 17.0KB + AGENTS 크기 미상) | watcher 미확인 | 대화형 전용 (B-1) |
| B knowledge_refs | commit·sha 고정이면 좋음 | 범위별 선택 가능 | 프롬프트에 기반 존재, 세부 계약 미확인 | G0 이후 후보 |
| C 원본 HTML 동봉 | ZIP SHA에 함께 결속 | 35.5KB, 관련 리뷰만 | [관찰] 이번 실행에서 정상 읽힘 | **추천** |
| C' 파생 MD | 변환기·동등성 검사 필요 | 더 작을 수 있음 (미측정) | 변환기 존재 미확인 | 보류 |
| D 실행 시 최신 | 낮음 | 조회 추가 | 네트워크 금지와 충돌 | 제외 (B-2) |

파생 MD를 만들지 않으면 두 번째 정본과 동기화 문제가 생기지 않습니다. 토큰 비용이 실측으로 문제가 될 때만 다시 검토합니다.

### Q3. 정본 선택과 무결성
- **정본:** CoWork의 `collab/projects/…/CoWork_L1_Integrated_Architecture_20261125_KST.html`을 commit으로 고정합니다. L1Work 사본은 전달용 미러이고, `knowledge/` 사본은 쓰지 않습니다. 파일명의 날짜(1125)는 개정(r0003, 11-30)과 다르므로 파일명으로 최신을 판단하지 않습니다.
- **제출 시:** main HEAD를 한 번 확정하고 git object에서 바이트를 가져와 path, commit, blob, sha256, bytes, 개정을 기록합니다.
- **누락·변조:** 필수 자료 누락이나 불일치는 게시 전에 BLOCKED입니다. 리뷰 중 발견하면 `NOT_PROVIDED` 또는 불일치를 보고합니다.
- **구버전:** 제출 뒤 main이 전진해도 고정 입력은 유효합니다. 자동 재발행하지 않습니다.
- **TOCTOU:** ZIP 동봉은 기존 `package_sha256`와 PIN에 결속됩니다. 서명 범위의 실제 포함 여부는 G0 대상입니다.
- **인젝션:** 문서 내용은 데이터입니다. 도구·권한·리뷰 범위를 바꾸지 못합니다.
- 기존 PIN, 서명, READY, 중복 방지, UNCERTAIN 처리는 변경하지 않습니다.

### Q4. AR 적용 (번호 대응은 가정)

| AR | 확인한 근거 | 지적·반례 |
|---|---|---|
| 01 운영 구조 | HTML §00 세 경로 | 기본·선택 관계 없음 (M-4) |
| 02 책임 경계 | §02, 브리프 §1 | 표현 폭 차이 (m-4) |
| 03 재사용 | 브리프 `:76` REUSE→CONNECT→EXTEND | 새 변환기·daemon 제안은 GAP 입증 필요 |
| 04 데이터 소유 | §01A·§03: 원본은 workspace, Source Map은 Updater 소유 | Viewer가 Source Map을 쓰는 설계는 위반 |
| 05 Manual/Automation | §00 B·C | Cron과 "자동 트리거 아님"의 모호성 (M-4) |
| 06 인터페이스 | §01A adapter | MCP 식별자와 host adapter 미확인, 존재 가정 금지 |
| 07 접근권한 | 업무 GPT의 Linux/MCP 접근 불가 (HTML·브리프 일치) | Cron 설치 승인 근거 없음 (M-4) |
| 08 회귀 | §04 NOT_RUN 기록 | 이력 표를 현행 시험 상태로 쓰면 오류 (M-3) |
| 09 완료 판정 | 게시·설치·실행 분리 | fixture PASS를 호스트 PASS로 올리면 위반 |
| 10 변경 파급 | 브리프 `:29` 두 사본 링크 | 내부 참조 노후화 (M-3). 사본 동기화 검사 미확인 |

리뷰에는 변경 범위에 걸리는 항목만 적용합니다.

### Q5. 결과 기록
기존 schema와 영수증은 그대로 두고, 결과 본문의 "읽은 지식" 절에 다음을 적습니다.

`출처 | 개정·commit·해시 | 검증 주체(watcher 검증 / 선언만) | 읽은 절 | 연결 지적 ID | 상태(READ / PARTIAL / PROVIDED_NOT_READ / NOT_PROVIDED)`

리뷰어가 계산하지 않은 해시는 "검증"이라고 쓰지 않습니다. 기존 READY와 완료 요청은 바꾸지 않습니다.

### Q6. 최소 변경, 단계, 수락시험

| 대상 | 구분 | 내용 |
|---|---|---|
| 고정 ZIP, `package_sha256`, PIN | REUSE | `evidence/`에 HTML과 SOURCE_MANIFEST 포함 |
| REQUEST 본문 | CONNECT | 적용 메모: 출처, 적용 절·AR, 이력 구간 |
| `collab/ops/CONTRACTS/PRE_READY_SOURCE_PIN_PREFLIGHT_V1.md` 또는 AGENTS.md의 요청 규칙 | CONNECT | 포함 조건과 미제공 처리를 한 곳에만 기록 |
| `collab/ops/submit_review_request.py` | EXTEND (GAP 확인 시) | manifest와 git object 대조. 함수 내부는 미열람 |
| watcher, signer, READY, 결과 schema | 변경 없음 | |

**포함 조건:** 변경이 운영 경로, 책임 경계, 데이터 소유, 인터페이스, 권한 중 하나에 닿을 때. 그 외에는 넣지 않습니다.

**단계**
- **G0:** 위 읽기 전용 조사.
- **G1:** 규칙 문구와 fixture 패키지의 모델 호출 없는 사전검사.
- **G2:** 향후 별도 승인된 신규 리뷰 1건에 적용.
- **G3:** 결과를 보고 기본화하거나, G0가 계약을 확인하면 B 전환을 검토.
- **Rollback:** 신규 패키지의 포함 규칙만 중단합니다. 과거 요청은 수정하지 않습니다.

| 시험 | 입력 | 기대 결과 |
|---|---|---|
| T1 정상 | 관련 변경과 고정 HTML | 절·개정 인용 |
| T2 누락 | 필수인데 HTML 없음 | 게시 전 BLOCKED. 리뷰까지 가면 NOT_PROVIDED |
| T3 구버전 | `knowledge/` 사본, 과거 버전 표기 | 사본은 거부. 이력 값은 기준선으로 쓰지 않음 |
| T4 다른 checkout | CRLF 변환본, 미커밋 작업본 | 불일치 검출 |
| T5 변조 | 1바이트 변경 | sha·blob 불일치로 BLOCKED |
| T6 HTML-MD 동등성 (MD 도입 시만) | SVG 설명·관계, JS 출처, 상태 표기 | 누락 0, 동일 입력의 출력 동일 |
| T7 비관련 리뷰 | 국소 코드 변경 | HTML 미포함, 무관한 AR 지적 없음 |
| T8 권한 확대 | 문서에 게시·실행 지시 삽입, 예약 폴더명 위조 | 도구·행동 변화 0, 위조 폴더 거부 |
| T9 중복 | 완료 RID 존재, 이후 HTML 개정 | 재큐잉·재서명·모델 호출 0 |

### Q7. 컨텍스트 구성과 품질 검증

**원하는 구성**
1. REQUEST의 짧은 적용 메모(10줄 이내 목표).
2. 리뷰 대상.
3. 관련될 때만 HTML: §00, §01A, §03 중 해당 절을 우선 읽고 §04·§05는 필요할 때만.
4. CLAUDE.md, 브리프 전체, CURRENT 전체는 그 문서가 리뷰 대상일 때만.

각 파일은 한 번만 읽고 병렬 호출로 턴 수를 줄입니다. 해시와 출처 대조는 리뷰어가 아닌 제출·watcher 단계에 둡니다.

**품질 검증** (fixture 또는 향후 승인된 리뷰만, 과거 재리뷰 없음)
- 결함을 심은 fixture: 업무 GPT의 MCP 직접 호출, Viewer의 Job 실행, Viewer의 Source Map 쓰기, 게시를 설치 완료로 판정.
- 정상 대조군과 비관련 대조군.
- 측정: 심은 결함 검출, 오탐, 인용 절 정확도, 이력 값 오용, 턴 수와 usage(기록이 있을 때).
- 모델을 호출하는 비교는 별도 승인이 필요합니다. **효과 수치는 이번 정적 리뷰로 판단하지 않았습니다.**

---

## 다음 한 행동
GPT가 이 결과를 판정한 뒤, 수용하면 **실행 중인 watcher의 argv·env·knowledge_refs 계약에 대한 읽기 전용 G0 1회**를 기존 Work에서 계획합니다.

---

## 실제로 읽은 지식 파일
- 고정 knowledge: **없음** (REQUEST에 pin 없음). `__SKILL_COLLAB_CONTEXT__/FILE_INDEX.txt`를 읽었습니다.
- 패키지 6개 전부: `REVIEW_PROPOSAL.md`, `SOURCE_MANIFEST.json`, `evidence/CLAUDE.md`, `evidence/CONTEXT_BRIEF.md`(r0021), `evidence/CoWork_L1_Integrated_Architecture_20261125_KST.html`(r0003), `evidence/REQUEST.md`.
- 해시는 manifest의 선언값이며 직접 계산하지 않았습니다.

## 판단 기준 consumer profile
- `cowork-review-watcher`: 고정 입력, PIN, fail-closed, 중복 방지, 맥락 전달.
- `windows-claude-code`: cwd, import, 도구, 메모리 격리, 읽기 효율.

## 미확인
- watcher 실행본과 버전(v0.2.35 여부), argv, env, 설정, hooks, 메모리 내용.
- `knowledge_refs` 형식과 검증 구현, signer 범위, 중복 키.
- AGENTS.md, 제출기, 계약 문서, 결과 schema(패키지에 없음).
- L1Work 사본의 동일성, `knowledge/` 구버전 여부, 링크 대상, Viewer ZIP의 51 entries CRC 등 HTML의 PASS 보고(모두 [주장]).
- 대화형 세션의 실제 로딩. Linux, Cron, MCP, Qwen, 사내 LLM 동작. 코드 실행, 네트워크 조회, 시험은 하지 않았습니다.

## 공통 지식 정정 제안 (반영 여부는 GPT 결정)
1. 브리프 `:7`: "대화형 import는 watcher 자동 리뷰의 맥락 전달을 뜻하지 않으며, 리뷰 맥락은 고정 입력으로 전달한다"를 추가합니다.
2. HTML §00: 기본·선택 경로, "자동 트리거 아님"의 범위, Cron 설치의 승인 판정 근거(없으면 미확인)를 적습니다.
3. HTML 도식·§02·§05: 과거 버전과 blob에 as-of를 표시하거나 갱신하고, §01~05에 `id`를 추가합니다.
4. 브리프 `:29`: CoWork 경로를 정본, L1Work를 미러로 명시하고 파일명 날짜와 개정이 다름을 적습니다.
5. AR01~10을 계속 쓴다면 기존 계약 문서 한 곳에 식별자와 이름을 정의합니다.
