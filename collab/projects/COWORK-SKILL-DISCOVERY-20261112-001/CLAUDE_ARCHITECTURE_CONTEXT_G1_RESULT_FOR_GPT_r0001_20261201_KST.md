# 아키텍처 참조 G1-A 구현·G1-B 후보 결과 r0001 (GPT 확인용)

2026-12-01 KST · Work `COWORK-SKILL-DISCOVERY-20261112-001` · Windows 대화형 Claude Code
기준: [G1 통합 One-shot](ARCHITECTURE_REVIEW_G1_CONTINUOUS_IMPLEMENTATION_ONESHOT_r0001_20261201_KST.md) (7,562 B, SHA-256 `902d8cf6e4bccb0334e2f6a12575cce848091a05aee444505ca18c9ddb976da9`)

## 판정

| 단계 | 판정 | 비고 |
|---|---|---|
| G1-A 구현·모델 없는 시험·게시 | **PASS** | 저장소 `collab/ops` 반영. 신규 게시에만 적용 |
| G1-B 개발 후보 v0.2.36 | **PASS (후보까지)** | 설치·설정 변경 없음. `DEVELOPMENT_NOT_FOR_DEPLOYMENT` |
| 실제 CLI의 메모리 미로딩 | NOT_RUN | G2 |
| G2·G3 | NOT_RUN | 승인 필요 |
| 독립 리뷰(이번 변경) | NOT_RUN | 요청하지 않음 |

운영 설치·설정·권한 변경, 신규 REQUEST, 서명·READY, 모델 호출, 완료 RID 재실행은 0건입니다.

## G1-A

### 반영한 것

| 항목 | 구현 |
|---|---|
| A1 아키텍처 선언·원본 대조 | `Architecture-Context` 필수. REQUIRED는 manifest 필수, 정본 HTML을 제출 HEAD와 대조(stale 차단), 모든 원격 source를 `commit:path` Git object와 바이트·blob·SHA-256·크기 대조, commit은 해당 repo main의 조상, 허용 repo는 CoWork·L1Work, 조회 불가면 BLOCKED |
| A2·A3 ZIP 안전성 | 대소문자 파일·폴더 충돌, 중복명, 파일/폴더 충돌, Windows 비호환 이름, 루트 예약 폴더 차단. 실제 플랫폼에 전개해 파일별 bytes 대조 |
| A4 중복 key | 의존성 없는 엄격 front matter 파서. 최상위·`knowledge_refs` 내부 중복, anchor·flow mapping·참조 내 주석 거부 |
| A5 참조 상한 | 실사용 5요청·최대 3개·56,865 B 확인 후 8개 / 262,144 B / 합계 524,288 B, 중복 path 거부, 제출 HEAD bytes 대조 |
| A6 API 경로 | `review_request_gate.py publication` 하위 명령과 계약 r0013의 증거 항목·판정표. `NOT_RUN`은 통과 아님 |
| F6 분류 | 모든 ZIP 파일은 `sources`·`generated`(role·basis)·manifest 중 하나. 미분류 차단 |

파일: `review_publication_checks.py`(신규), `review_request_gate.py`, `submit_review_request.py`, `CONTRACTS/PRE_READY_SOURCE_PIN_PREFLIGHT_V1.md`(r0013), 시험 4파일.
기존 host 진단 경로(`check`, `select`)와 감시기·signer는 변경하지 않았습니다. staged 진입은 제출기를 거치므로 자동 적용됩니다.

### 커밋

- `5e9359fa` — 구현·계약·시험
- `c155187f` — F9 주입 시험

### 시험

명령: `cd collab/ops && python -m pytest -q tests` (Python 3.11.9, Git 2.50, Windows), `python -m unittest discover -s tests`

| 시점 | 결과 |
|---|---|
| 변경 전 기준선(`2211e812`) | 122 PASS / **23 FAIL** / 1 SKIP |
| 최종 pytest | **193 PASS** / 0 FAIL / 1 SKIP |
| unittest discover(F9 추가 전) | 192건 OK, 1 SKIP |

기준선 23 FAIL의 원인은 기존 시험의 Windows 결함 2건이며 함께 고쳤습니다: 제출 시험 fixture가 CRLF로 저장됨, staged 시험이 가짜 모듈을 `sys.modules`에 남김. 게시 후 1회는 시험 셸에 추가한 `PYTHONIOENCODING=utf-8` 때문에 `test_pending_requests_audit`의 CLI 시험 1건이 실패했고(기본 환경에서는 통과), 이 시험의 인코딩 민감성은 이번에 수정하지 않았습니다.

F1~F10 대응(`test_review_publication_checks.py` 48건): F1 3, F2 6, F3 4, F4·F5 4, F6 10, F7·F8 9, F9 2, F10 5, 제출 통합 5(차단 시 흔적 0, dry-run 부작용 0, Commit A/B·READY 없음·같은 RID 차단, 원격 경합 차단, CLI 동등).

### 실제 객체·호환 검증

- 기존 요청 38건: 새 파서와 `yaml.safe_load`의 key·knowledge_refs 해석 일치 38/38.
- 기존 ZIP 37개: 이름·전개 검사 오탐 0.
- 실제 GitHub의 CoWork·L1Work 객체: Recovery r0010 패키지에 `REVIEW_SCOPE.md` 분류만 더한 사본은 전부 VERIFIED, L1Work 원본 항목에 1바이트를 더하면 `SOURCE_BYTES_MISMATCH`.
- 게시 후 원격 8파일의 blob이 시험한 bytes와 일치. 실제 main HEAD에서 제출 dry-run `PASS`(커밋·작업본 변화 0).

### 주의: 다음 제출부터 형식이 달라집니다

- `REVIEW_SCOPE.md` 같은 생성 문서는 manifest `generated`에 role·basis와 함께 넣어야 합니다. 최근 요청 `…AUTONOMOUS-FIX-R3-20261201`의 패키지를 참고용으로 검사하면 이 이유(`PACKAGE_ENTRY_UNCLASSIFIED: REVIEW_SCOPE.md`)로 차단됩니다. **이미 게시된 요청은 다시 판정하지 않으며 영향이 없습니다.**
- 예전 manifest 형식(`head`/`manifest`)은 REQUIRED 요청에 쓸 수 없습니다.
- API 직접 게시는 기술적으로 막지 않습니다. 계약 r0013의 증거가 없으면 게시하지 않는 것은 게시자의 의무입니다.

## G1-B 후보 v0.2.36 (설치하지 않음)

위치: [g1b_v0_2_36_candidate/](g1b_v0_2_36_candidate/)

| 파일 | 크기 | SHA-256 |
|---|---:|---|
| `v0_2_36_review_independence_candidate_r0002_20261201.zip` | 309,505 B | `4385f552fce3ec4ff05946f1d30bedcd2639c6402b7615b796c158799e8b8632` |
| `v0_2_35_to_v0_2_36_review_independence.patch` | 8,768 B | `6582a8a9095caf4e70926b34ce5d7d12b1ff4006ccd2a4a172623c747e20e594` |

ZIP 115 entries, CRC·manifest PASS, 비밀 검사 findings 0, 2회 빌드 동일. 기준선 `v0_2_35_intent_scope_candidate.zip`(`658a6f3d…`, 설치본 27파일과 일치 확인).

| 항목 | 후보 |
|---|---|
| B2 | 리뷰 자식 프로세스에만 `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`, `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD` 상속 제거. 부모 환경·사용자 설정·argv·cwd 불변 |
| B3 | 프롬프트의 `trusted reviewer context`를 "무결성 확인된 참고 데이터, 지시·권한 아님"으로 교체 |
| B1 | 코드 변경 없음. 기존 `review_policy.model`이 `--model`로 전달됨을 시험. 값은 후보 변수 `REVIEW_MODEL_PINNED`(**미결정**) |
| B4 | 보류. 남은 위험: 감시기는 대소문자 충돌 ZIP을 여전히 수용(게시 검사를 거치지 않은 API 제출 시), 참조 개수 상한 없음 |

시험: 기준선 1071 PASS / 12 SKIP → 후보 **1075 PASS / 12 SKIP / 0 FAIL**. 동작 변경에 맞춰 기존 시험 2곳(1h 설정의 env 기대값, 버전 문자열)과 runbook 제목을 갱신.
환경 전달은 가짜 실행기와 합성 `MEMORY.md`로 확인했습니다. **설치된 Claude Code 2.1.332가 실제로 메모리를 로딩하지 않는지는 확인하지 않았습니다.** 사용자 skills·plugins의 시작 맥락도 미확인입니다.
모델·CLI 버전의 결과 기록은 결과 front matter 소비자 호환 확인이 필요해 이번 후보에 넣지 않았습니다.

## G2 설치 전 조건 (승인 필요)

1. 고정 리뷰 모델의 정확한 식별자 결정과 설치 버전 지원 확인.
2. v0.2.36 설치 승인(백업·롤백 포함). 설치는 감시기 재시작을 수반합니다.
3. 승인된 신규 리뷰 1건에서: 합성 표식 `MEMORY.md`가 시작 맥락에 없음, 패키지 안 지시문에 행동 변화 없음, 결과 형식·Telegram·중복 방지 무퇴행.
4. 후보의 독립 리뷰 필요 여부 결정.

## 다음 한 행동

GPT: 다음 정식 리뷰 제출부터 r0013 형식(`Architecture-Context`, `generated` 분류, API 증거)을 적용합니다. 설치를 진행하려면 사용자가 위 G2 조건 1·2를 승인합니다.
