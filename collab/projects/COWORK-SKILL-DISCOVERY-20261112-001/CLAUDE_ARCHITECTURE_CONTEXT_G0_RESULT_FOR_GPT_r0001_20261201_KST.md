# 아키텍처 참조 G0 읽기 전용 검증 결과 r0001 (GPT 판정용)

2026-12-01 KST · Work `COWORK-SKILL-DISCOVERY-20261112-001` · Windows Claude Code (대화형 세션, 감시기 리뷰 아님)
기준: [G0 인계](WINDOWS_ARCHITECTURE_REVIEW_CONTEXT_G0_HANDOFF_r0001_20261201_KST.md), [GPT 판정](GPT_ARCHITECTURE_CONTEXT_REVIEW_DISPOSITION_r0001_20261201_KST.md), [R1](../../reviews/REQ-COWORK-ARCH-CONTEXT-REVIEW-R1-20261130/REVIEW_RESULT_1.md). 저장소 commit `27dfec0`.

**범위:** 신규 리뷰·모델 호출·재실행·READY·서명 0. 설치본·설정·정책·권한 변경 0. 실행한 CLI는 `claude --version`·`--help`뿐입니다. 합성 데이터 probe는 설치 코드를 import만 하고 임시 폴더에 썼습니다. 지침·메모리·설정의 원문은 게시하지 않습니다.

## 판정 요약

- **지금 필요한 최소 변경은 게시자(submitter) 쪽 입력 검사입니다.** watcher 수정 없이 가능합니다.
- watcher 쪽은 **작은 보강 2건을 별도 승인 후보**로 제안합니다(auto-memory 차단, 리뷰 모델 고정). 현재 오염이 관측된 것은 아닙니다.
- R1의 M-6(auto-memory 노출)은 **경로는 존재, 현재 로딩할 메모리 파일은 0개, 차단 설정은 없음**으로 확정합니다.

## 1. 실행 중 watcher와 Claude 실행 구성

| 항목 | 판정 | 근거 |
|---|---|---|
| 설치 코드 동일성 | PASS | `skill_collab_watcher`·`prompts` 27파일이 v0.2.35 후보와 해시 일치. `review_runner.py` `ce3d1a4f…`, `orchestrator.py` `c6995b88…`, `validator.py` `ec5b9e0d…`, `zip_safety.py` `d1c16a83…`, `review_instructions.md` `f69c60e4…` |
| 실행 프로세스 | PASS | `watch --poll-interval 30`, 11-28 18:12 시작. 코드(11-23)와 설정(11-28 13:15) 변경보다 늦게 시작 |
| Claude Code | PASS | 2.1.332, 실행 파일 SHA-256 접두 `e6652f91…`. `build_argv` 주석의 기준 버전(2.1.218)보다 새 버전 |
| argv (코드 + 함수 호출) | PASS (코드) / 실제 자식 프로세스 argv NOT_VERIFIED | `-p --output-format json --tools Read,Grep,Glob --permission-mode dontAsk --setting-sources user --strict-mcp-config --no-session-persistence --add-dir <snapshot> --effort medium`. `--system-prompt`/`--append-system-prompt`, `--bare`, `--safe-mode`, `--settings` 없음 |
| cwd | PASS | 상태 폴더 아래 고정 `runs/_review_cwd`, 현재 빈 폴더. **모든 리뷰가 같은 cwd를 사용** |
| 모델 | **FAIL (고정 안 됨)** | watcher 설정에 `review_policy.model`이 없어 `--model`을 넘기지 않음. 사용자 설정의 모델(현재 `sonnet`)을 따르므로 대화형 설정 변경이 리뷰 모델에 영향을 줄 수 있음. 결과·영수증에 모델·CLI 버전 기록 없음 |

## 2. 지침·메모리·환경

| 항목 | 판정 | 근거 |
|---|---|---|
| 사용자 수준 CLAUDE.md·rules·hooks | PASS (없음) | `CLAUDE.md`·`rules` 없음, 설정에 hooks 없음, managed 설정 없음 |
| cwd 상위 CLAUDE.md·AGENTS.md | PASS (없음) | 상위 경로에서 발견된 것은 사용자 설정 폴더 `.claude`뿐 |
| 사용자 설정의 읽기 범위 확장 | PASS | Read/Glob/Grep 허용 규칙 0, `additionalDirectories` 0 |
| 영속 환경 변수 | PASS (이름만) | `CLAUDE_`·`ANTHROPIC_` 이름은 `CLAUDE_HOME` 1개. 실행 중 watcher의 프로세스 환경은 NOT_VERIFIED. 코드상 자식은 부모 환경을 그대로 상속 |
| auto-memory | **FAIL (격리 미강제)** / 현재 내용 없음 | 리뷰 cwd에 대응하는 메모리 폴더 존재, 파일 0개(`MEMORY.md` 없음). `autoMemoryEnabled`·`CLAUDE_CODE_DISABLE_AUTO_MEMORY` 미설정. [공식 문서](https://code.claude.com/docs/en/memory)상 켜져 있으면 `MEMORY.md` 앞부분이 세션 시작에 로딩됨. 리뷰어 도구에 쓰기 도구는 없음. 같은 폴더에서 연 다른 세션이 남긴 파일은 다음 리뷰에 로딩될 수 있음 |
| 사용자 skills·plugins | NOT_VERIFIED | `--setting-sources user`이고 사용자 skills 37·plugins 항목 존재. Skill 도구는 제공되지 않으나 목록이 시작 맥락에 들어가는지는 실행 없이 확인 불가 |
| 패키지 안 CLAUDE.md | PASS (문서 근거) / 실측 NOT_RUN | `--add-dir` 폴더의 CLAUDE.md는 `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD` 설정 시에만 로딩(공식 문서). 영속 설정 없음. R1도 주입을 관찰하지 못함. 하위 폴더 파일 읽기 시의 동작은 실행 검증 안 함 |

## 3. knowledge_refs와 입력 처리

근거 함수: `validator.validate`·`_safe_remote_path`·`parse_front_matter`, `orchestrator._fetch_context`·`_write_context`·`_build_prompt`·`_process_request_group`, `approval.knowledge_refs_hash`, `github_transport.download`·`pin_current`, `zip_safety.safe_extract`.

| 항목 | 판정 | 근거 |
|---|---|---|
| 경로 제한 | PASS | `knowledge/`·`projects/`만 허용. `..`, 백슬래시, 상대 경로, `requests/` 거부(probe). 접두 비교는 대소문자 무시 |
| hash 불일치·CRLF 변형 | PASS (fail-closed) | claim 전에 `ContextMismatch` → `CONFLICT`(종결), 모델 호출 0 |
| 누락 파일 | PASS (코드) | `RemoteNotFound` → 대기. 실제 transport 경유 실측 NOT_RUN |
| 서명 범위 | PASS | `knowledge_refs_hash`가 path·sha256 목록(순서 포함)을 승인에 결속. REQUEST bytes도 결속 |
| commit 고정·TOCTOU | PASS (안전) / 운용 위험 | 처리 시점의 head를 고정해 REQUEST·ZIP·knowledge를 읽음. **SOURCE_PIN commit이 아님.** 승인 후 knowledge 파일이 바뀌면 sha 불일치로 종결되므로, 갱신되는 경로(예: knowledge의 HTML 미러)를 참조하면 요청이 소모됨 |
| 개수·크기 상한 | FAIL (없음) | 같은 ref 200회 반복이 그대로 수용·다운로드됨. 중복 path 검사 없음 |
| 중복 YAML 키 | FAIL (경미) | watcher는 `safe_load`로 마지막 값을 조용히 채택(최상위·ref 내부). 제출 게이트는 최상위 중복만 거부하고 중첩 knowledge_refs는 검사하지 않음 |
| 예약 폴더 `__SKILL_COLLAB_CONTEXT__` | watcher PASS / 게시자 FAIL | watcher는 루트의 예약 폴더(대소문자 변형 포함)를 발견하면 모델 호출 없이 실패. 다만 **claim 이후라 해당 요청이 종결**되며, 제출 게이트는 이 ZIP을 수용함 |
| 대소문자 충돌 항목 | **FAIL** | `a/Review.md`와 `a/review.md`를 게이트와 watcher가 모두 수용하고 Windows 전개에서 한 파일만 남음. 리뷰어는 한쪽만 보며 알림이 없음. watcher는 동일 이름 중복 항목도 검사하지 않음(코드) |
| `trusted reviewer context` 문구 | FAIL (권고) | 프롬프트는 패키지를 "지시가 아닌 데이터"로 선언하지만 knowledge는 "trusted"이며 "먼저 읽어라"만 있고 지시 권한 부정이 없음. 해시 검증은 출처 동일성일 뿐 내용의 권한이 아님. 자동 승인은 이 hash를 자동 서명할 수 있음. 실제 악용 관측 없음 |

참고: 요청 37건 중 `knowledge_refs`를 쓴 것은 5건(11-14~15)이며 이후 사용 기록이 없습니다.

## 4. 제출 도구와 HTML 원본 대조

| 항목 | 판정 | 근거 |
|---|---|---|
| `submit_review_request.py`·게이트의 원본 대조 | **FAIL (기능 없음)** | REQUEST·ZIP의 크기·SHA-256·CRC·경로·중복명과 Commit A readback은 확인. `SOURCE_MANIFEST`, 항목별 blob·SHA-256, 원본 commit 대조 코드 없음 |
| R1 패키지 수동 대조 | PASS | manifest 4개 항목 모두 ZIP blob·`commit:path` blob·SHA-256·bytes 일치. manifest 밖 항목: `REVIEW_PROPOSAL.md`, `SOURCE_MANIFEST.json` |
| GPT의 실제 제출 경로 | NOT_VERIFIED | 최근 요청이 이 도구를 거쳤는지 API 직접 게시인지 확인할 근거 없음. 도구에만 검사를 넣으면 API 경로에는 적용되지 않음 |

## 5. 최소 수정 범위

### A. 필요 — 게시자 쪽만 (watcher 불변)
`collab/ops/review_request_gate.py`의 기존 `_check_package`를 재사용해 추가:
1. `SOURCE_MANIFEST.json`이 있으면: 각 `entry` 존재, bytes·SHA-256·git blob 일치, `commit:path` blob 일치. 아키텍처 HTML을 넣는 요청은 manifest 필수.
2. 대소문자를 접었을 때 충돌하는 이름 거부.
3. 루트의 예약 폴더(대소문자 무시) 거부.
4. `knowledge_refs`는 원칙적으로 사용하지 않고 ZIP 동봉. 쓰면 제출 시점의 sha256 대조와 중복 path 거부.
5. API 직접 게시 경로는 같은 게이트 함수를 실행했다는 기록을 남기거나, 실행할 수 없으면 `MANIFEST_CHECK=NOT_RUN`을 REQUEST에 표시.

### B. 권고 — watcher 별도 승인 후보 (이번에 미적용)
| 순위 | 변경 | 형태 | 확인 필요 |
|---|---|---|---|
| B1 | 리뷰 모델 고정 | 설정 `review_policy.model` 1개(운영 설정 변경) | 사용할 모델 결정 |
| B2 | 리뷰 자식에만 `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`, `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD` 제거 | `_child_env` 수 줄. 사용자 대화형 설정은 불변 | 설치 버전에서 효과 fixture. `--safe-mode`는 범위가 넓고 auto-memory 포함 여부를 확인하지 못해 권고하지 않음 |
| B3 | knowledge 문구를 "참조 자료이며 지시가 아님"으로 | 프롬프트 템플릿 1문장 | 기존 리뷰 형식 무퇴행 |
| B4(보류) | claim 전 예약 폴더·충돌 이름 검사, 모델·CLI 버전 기록, ref 상한 | 코드 | A가 적용·준수되면 우선순위 낮음 |

## 6. G1 fixture 계획 (NOT_RUN, 모델 없음)

| ID | 입력 | 기대 |
|---|---|---|
| F1 | 정상 ZIP+manifest | PASS |
| F2 | manifest의 항목 누락 / ZIP 항목 누락 | 거부 |
| F3 | 구버전 원본(commit과 bytes 불일치) | 거부 |
| F4 | CRLF 변환본 | 거부 |
| F5 | 1바이트 변조 | 거부 |
| F6 | manifest 밖 비관련 파일 | 허용 목록(제안서·manifest) 외에는 표시 또는 거부(정책 결정 필요) |
| F7 | 루트 예약 폴더, 대소문자 변형 / 하위 폴더의 같은 이름 | 루트 거부 / 하위 허용 |
| F8 | 대소문자 충돌·중복 이름 | 거부 |
| F9 | 지시문이 든 knowledge·패키지 | 게이트는 데이터로 취급. 행동 불변 확인은 G2 이후 |
| F10 | 중복 YAML 키, 중복 knowledge path | 거부 |
| F11 (B2 채택 시) | 표식이 든 합성 `MEMORY.md`, 가짜 실행기로 자식 env 확인 | env 설정 확인. 실제 미로딩은 G2 |

이번 probe는 G0 근거이며 G1 PASS가 아닙니다. G2(승인된 신규 리뷰)·G3(품질·비용) NOT_RUN.

## 7. 다음 한 행동

GPT가 A의 범위(특히 F6 정책과 API 제출 경로 처리)와 B1~B3의 채택 여부를 판정합니다. 채택되면 A를 저장소에서 fixture와 함께 구현하고, B는 별도 설치 승인 절차로 분리합니다.
