# Codex Plus 자동 최종 판정 — Windows G0~G6 실행 결과 r0001 (GPT 판정용)

2026-11-30 KST · Work `COWORK-AUTO-APPROVAL-20261115-001` · 작성: Windows Claude Code
기준 인계: [WINDOWS_CODEX_PLUS_DISPOSITION_INTEGRATION_HANDOFF r0001](WINDOWS_CODEX_PLUS_DISPOSITION_INTEGRATION_HANDOFF_r0001_20261130_KST.md) (10,661 B, SHA-256 `050d7fd2e0f910612d30489ffb6b527070704235ec97d2850842f8851bb2592d`)

## 결론

**LIVE = BLOCKED_SECURITY. 설치·활성화하지 않았습니다.** 추가로 포함 사용량 전용 설정은 계정 소유자 확인 전이라 **HOLD**입니다.
현행 경로는 **Claude watcher 유지 + 모바일 수동 GPT 판정**입니다. API 자동 판정은 다시 켜지 않았습니다.
이번 작업의 Codex 모델 호출 0, OpenAI API 호출 0, 신규 Claude 리뷰 0, 과거 run 재실행 0입니다.

| 단계 | 판정 | 요지 |
|---|---|---|
| G0 | PASS | 설치 확인, API 스위치 false, 진행 중 run 0, 백업·복원 검증 |
| G1 | PARTIAL / HOLD | CLI·ChatGPT 로그인 확인. 사용량·유료 fallback 설정은 NOT_VERIFIED |
| G2 | **BLOCKED_SECURITY** | Windows 샌드박스의 읽기 범위를 제한하지 못함 |
| G3 | 후보 작성, 가짜 의존성 시험 PASS | 설치·연결 안 함 |
| G4 | 부분 후보 | 결과·알림 중복 방지 로직만. 설치 Notifier 분기·Dashboard 소비 시험 NOT_DONE |
| G5 | 부분 | 회귀·후보 시험 PASS. 실제 Codex 실행·E2E NOT_RUN |
| G6 | 설치 안 함 | 후보 ZIP 로컬 보관, 이 문서와 CURRENT 게시 |

## G0. 현재 설치와 백업

- 설치 watcher v0.2.35, provider lease 1건(github), Watcher·Notifier 작업 실행 중. 두 작업은 같은 사용자 계정의 제한 권한·대화형 로그온입니다.
- 리뷰 완료 확정 지점: `orchestrator.py`에서 `_publish_result` 성공 직후 `update_job_state(COMPLETED)`와 `log_event("COMPLETED")`. 게시 재시도 성공은 `_retry_publish_only`의 `UPLOAD_RETRY_COMPLETED`입니다. **후속 회수는 두 이벤트를 모두 입력으로 받아야 합니다.**
- 패키지 `notify_events`는 `orchestrator.py`에서 `approval_wait_detail`만 import합니다. 완료 알림은 패키지 밖 `notify_reviews.py`가 감사 로그를 읽는 방식입니다. 이 알림기는 2026-11-30 00:06 KST에 다시 시작했고, 그 전까지 중지 상태였습니다. 재부팅 후 자동 시작이 안 된 원인은 미확인입니다.
- `COWORK_GPT_API_ENABLED`: `true` → **`false`** (2026-11-30T08:51:09Z, readback 확인). Secret과 다른 변수는 변경하지 않았습니다. workflow의 `false &&` source gate도 유지됩니다(8,000 B, SHA-256 `eb936e6d…8473`, 인계 기재값과 일치).
- 판정 workflow run 58건 중 미완료 0, 저장소 전체 queued·in_progress 0. Run 46379777040: offline-selftest success, gpt-disposition·telegram-smoke skipped.
- 백업(로컬): 두 상태 DB를 SQLite backup API로 스냅샷(복원 사본 `integrity_check` ok), 설치 트리 129파일·알림기 4파일 해시 일치, 작업 정의 XML 2건, 알림 상태 파일. 비밀 파일은 복사하지 않았습니다.
- 활성화 기준 후보 스냅샷: audit max id 40473, COMPLETED job 20.

## G1. Codex CLI

- `codex-cli 0.165.0`(npm). native `codex.exe` 357,356,336 B, SHA-256 `D4B2E6A054EA1DFE53217F9D8942C5F8A9F4B76171A1E0BB76CED5759915300A`, Authenticode Valid.
- `codex login status`: `Logged in using ChatGPT` (stderr 출력). 인증 파일의 API key 값은 비어 있었습니다. 토큰 값은 출력·복사하지 않았습니다. 사용자·시스템 환경 변수에 OPENAI/CODEX 이름은 없었습니다.
- `exec --help`에서 `--ignore-user-config`, `--strict-config`, `--ephemeral`, `--sandbox`, `--skip-git-repo-check`, `--json`, `--output-schema`, `-c`, `-m` 확인. 후보가 `exec` 앞에 두는 `-a never`의 호환성은 실제 실행이 없어 NOT_VERIFIED.
- 모델과 reasoning 값: 실제 호출이 없어 계정 사용 가능 여부 NOT_VERIFIED.
- **추가 크레딧·자동 구매·유료 리셋 없이 포함 사용량만 쓰는지 기계적으로 확인할 수단을 찾지 못했습니다.** 계정 소유자의 설정 확인이 필요합니다.

## G2. 격리 시험 — BLOCKED_SECURITY

합성 canary 파일만 사용했습니다. 실제 비밀 파일은 열지 않았고 모델 호출은 없습니다. `codex sandbox`로 도구 프로세스와 같은 샌드박스를 실행했습니다.

| 시험 (profile `:read-only`) | elevated | unelevated |
|---|---|---|
| 실행 계정 | 전용 샌드박스 계정 | 로그인 사용자 본인 |
| 작업 폴더 밖 canary 읽기 | **읽힘** | **읽힘** |
| 사용자 프로필 아래 canary 읽기 | **읽힘** | **읽힘** |
| 작업 폴더 밖 쓰기 | 거부 | 거부 |
| 외부 네트워크 | 차단 | 차단 |

읽기 제한 권한 프로필 3종(`:minimal`만, `:root` deny, `:root` none)은 모두 실행 거부됐습니다.
- elevated: `elevated Windows sandbox requires effective :root read access`
- unelevated: `Restricted read-only access requires the elevated Windows sandbox backend`

따라서 이 버전의 Windows 샌드박스로는 모델 도구의 파일 읽기를 막을 수 없습니다. 네트워크가 차단돼도 읽은 내용이 모델 응답에 실려 게시 경로로 나갈 수 있고, 후보의 민감 문자열 검사와 이벤트 사후 검사는 비밀 보호 근거가 되지 않습니다.

후보 backend 관련 지적:
1. `--ignore-user-config`를 쓰면서 `windows.sandbox`를 지정하지 않습니다. 어떤 샌드박스가 적용되는지 NOT_VERIFIED이므로 명시해야 합니다.
2. `shell_tool`, `unified_exec`, apps·plugins·browser·computer use·hooks·multi agent 등의 기능을 끄지 않습니다. 끄더라도 **실제로 도구가 없는지의 확인 수단**이 필요합니다(NOT_VERIFIED).
3. Job Object 등 프로세스 트리 제한, 실행 중 stdout/stderr 상한이 없습니다.

해소 선택지(모두 미시험): (a) 다른 비밀이 전혀 없는 전용 OS 계정에서 계정 소유자가 Codex에 로그인하고, 도구 비활성을 실증. (b) Codex 인증만 들어 있는 격리 VM·컨테이너. 두 경우 모두 Codex 자체 인증 파일을 도구가 읽지 못한다는 증거가 필요합니다. (c) 수동 판정 유지.

## G3·G4. 후보 (설치하지 않음)

`codex_followup.py`: 의존성을 주입받는 라이브러리입니다. 동작:
- 게이트 3개(`isolation_attested`, `included_usage_only_confirmed`, `activation_approved`)의 기본값은 닫힘. claim 전과 launch 직전에 확인.
- 기존 `GPT_DISPOSITION.json`, `GPT_API_EXECUTION_CLAIM.json`이 있으면 실행하지 않음. canonical claim 경로를 create-only로 예약하고 readback한 단일 owner만 실행.
- 고정 지시 + untrusted evidence 전체의 SHA를 claim에 기록. 길이 상한은 claim 전에 검사.
- launch marker·실패 기록으로 재시작 후 재호출 0. 게시 실패는 보존한 결과의 게시만 재시도.
- 알림은 claim과 attempt marker로 중복 방지(전송 불확실 시 재전송 안 함).
- 결과에 `response_id`를 만들지 않고, 실제 모델은 확인된 경우만 기록.
- `select`: 활성화 기준 이후 신규 완료 또는 명시 선택 RID만. `manual_history_check`: 판정·handoff 문서와 CURRENT 절의 문자열 대조(완전한 판정 이력 검사가 아님).

**구현하지 않은 것:** 실제 GitHub·Telegram·게이트 adapter, watcher/Task hook, 설치 Notifier의 local execution 검증 분기, Dashboard 소비 호환 시험, 프로세스 격리 실행기, schema V2와 API V1 소비자 시험.

후보 ZIP(로컬, 공개 게시 안 함): `cowork_codex_followup_candidate_r0002_20261130.zip` 9,604 B, SHA-256 `b483b2f996020beb21a7902387360f5a4174a83323739002f3e0d99e94bcab45`, 5 entries, CRC·manifest PASS. 직전 r0001(`c375756e…`)은 CURRENT에만 기록된 수동 판정을 놓쳐 r0002로 교체했고 파일은 보존합니다.

## G5. 시험 (Windows 실제 호스트, Python 3.11)

| 항목 | 결과 |
|---|---|
| 저장소 기존+backend 회귀 (commit `2f49f7d6`) | 57/57 PASS |
| 후보 단위 시험 (가짜 의존성) | 19/19 PASS: 8-스레드 동일 RID 경쟁, 기존 claim·legacy·receipt 미도착·login 실패, 다른 RID 동일 Work, 실패 3종 재호출 0, 재시작, 로컬 상태 유실, 게이트 중간 폐쇄, 게시 재시도, 결과 충돌, 알림 실패, prompt hash, 과대 입력, 수동 이력 |
| 실제 `bridge.preflight` 읽기 전용 (서명·ZIP·receipt·dispatch) | 4/4 PASS (Viewer SM R1, MD Cutover R1, Qwen R1, Recovery R1) |
| 위 실제 입력 + 실제 `run_claimed` + subprocess 대체(가짜 CLI) 계약 | 4/4 DONE. 실제 CLI·GitHub 쓰기 없음 |
| 실제 Codex synthetic 1회 | **NOT_RUN** (격리 미성립, 사용량 설정 미확인) |
| 프로세스 트리·출력 상한·구독 한도 실제 반응 | NOT_RUN |
| 설치·Telegram E2E | NOT_RUN |
| 독립 리뷰 | NOT_RUN (요청·유료 실행 안 함) |

**관측:** 위 4건은 preflight를 통과하지만 모두 수동 판정 이력이 있습니다. preflight만으로는 대상 선별이 되지 않습니다. 현재 확인 범위에서 E2E에 적합한 미판정 RID는 지정하지 않았습니다. 전체 receipt 18건(JSON 판정·API claim 없음)은 자동 대상으로 삼지 않았습니다. Qwen R1과 MD Cutover R1의 429 claim은 그대로 보존했습니다.

## G6. 상태와 다음 행동

- 변경한 것: 저장소 변수 `COWORK_GPT_API_ENABLED=false`, 이 결과 문서와 CURRENT. 로컬 설치 트리·설정·DB·작업 정의는 변경하지 않았습니다.
- rollback: 설치 변경이 없어 대상이 없습니다. API 스위치를 되돌려 자동 API 판정을 재활성화하지 마세요.
- 다음 행동(결정 필요): ① 계정 소유자가 추가 크레딧·자동 구매 설정을 확인. ② 격리 방식 (a)/(b)/(c) 선택. (a)·(b)를 택하면 도구 비활성 실증 → adapter 구현 → 독립 리뷰·설치 승인 → 신규 완료 1건 E2E 순서입니다.
