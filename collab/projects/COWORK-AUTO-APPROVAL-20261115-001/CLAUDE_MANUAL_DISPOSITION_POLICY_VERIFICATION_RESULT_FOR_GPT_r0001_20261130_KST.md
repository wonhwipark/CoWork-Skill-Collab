# 협업 운영 정책 적용·검증 결과 r0001 (GPT 판정용)

2026-11-30 21:35 KST · Work `COWORK-AUTO-APPROVAL-20261115-001` · Windows Claude Code
기준: `collab/CONTEXT_BRIEF.md`, 같은 Work `CURRENT.md`(commit `86045ec5`)의 사용자 최종 결정, 설치된 watcher v0.2.35와 알림기.

## 결론

핵심 경로(요청 감지 → 범위 내 자동 승인 → 리뷰 → 결과·영수증 → Telegram)는 동작합니다. API 자동 판정은 OFF이고 파이프라인에 Codex 의존성은 없습니다.
알림기에서 **결함 4종**을 확인해 3종을 고쳤고, **재부팅 후 자동 시작 결함은 Windows 권한 거부로 미해결**입니다.
신규 유료 리뷰·모델 호출·승인 서명·재시도는 0건입니다.

## 항목별 판정

| # | 항목 | 판정 | 근거 |
|---|---|---|---|
| 1 | Watcher 동작 | PASS | 작업 Running, 최근 스캔 OK(`dispatched 0, pending 15`), 상태 DB quick_check ok, 중복 디스패치 key 0 |
| 2 | Notifier 동작(현재 세션) | PASS | 작업 Running, 프로세스 2, 알림 위치가 감사 로그를 따라감, 미발송 알림 0 |
| 3 | Notifier 재부팅 후 자동 시작 | **FAIL** | 아래 D1. 수정 시도 `Access is denied` |
| 4 | 신규 요청 자동 처리 조건 | PASS (조건) / 신규 E2E NOT_RUN | 위임 enabled, 만료 2026-12-16 19:47:50 KST, Claude 로그인 확인. 최근 실처리 2건(11-28 Viewer SM R1, 11-29 MD Cutover R1) 완료 |
| 5 | 결과·영수증 게시 | PASS (기존 기록·시험) | COMPLETED 20건, UPLOAD_FAILED·CONFLICT 0건. 게시 재시도 경로의 실제 발생 0건 |
| 6 | Telegram 설정·전달 경로 | PASS (API 수락까지) | getMe ok, 알림 위치는 전송 수락 후에만 전진, 11-29 완료 기록 통과. 휴대폰 수신은 사용자 확인 사항 |
| 7 | 이번 수정분의 실제 발송 | NOT_RUN | 해당 이벤트가 아직 발생하지 않음. 가짜 송신 시험만 |
| 8 | OpenAI API 자동 판정 OFF | PASS | `COWORK_GPT_API_ENABLED=false`(11-30T08:51:09Z), workflow `gpt-disposition`의 `false &&` gate, 최신 run 46379777040에서 job skipped. Secret 값은 조회하지 않음 |
| 9 | Codex 의존성·자동 실행 | PASS | 설치 watcher·알림기 코드/설정에 codex·OpenAI API 참조 0, 예약 작업·Run 키·시작 폴더에 codex 항목 0, 후보 미설치. ChatGPT 데스크톱 앱의 자체 codex 프로세스는 실행 중이며 파이프라인과 무관(변경 안 함) |
| 10 | GPT 판정 수동 | PASS | 자동 판정 경로 없음. 완료 알림은 "GPT에 보낼 문구"를 안내 |
| 11 | 서명·입력 무결성·중복 방지 | PASS (회귀) | 설치 트리 사본 pytest: 1차 1068 PASS / 2 FAIL / 13 SKIP. 2 FAIL은 설치 트리에 없는 3개 파일이 사본에 빠진 탓이며, 파일 보충 후 해당 시험 파일 3/3 PASS. 설치본 변경 없음 |

## 확인한 결함과 조치

**D1. 알림 작업 로그온 트리거 대상 오류 — 미해결**
등록된 트리거 사용자가 실행 계정이 아니라 `Mandatory Label\Medium Mandatory Level`입니다. 설치 스크립트가 도메인 없이 `$env:USERNAME`을 넘겼고, 해당 PC의 계정 이름이 SDDL 무결성 수준 약자와 겹쳐 잘못 해석된 것으로 판단합니다(추정). 감시기 작업의 트리거는 올바릅니다. 실행 계정(principal)·동작·설정은 정상입니다.
- 조치: 설치 스크립트의 해당 줄은 `"$env:USERDOMAIN\$env:USERNAME"`으로 수정. 등록된 작업의 트리거 변경은 권한 거부로 미적용.
- 필요 조치(사용자, 같은 계정의 관리자 PowerShell):
  `Set-ScheduledTask -TaskName 'SKILL-COLLAB-Notifier' -Trigger (New-ScheduledTaskTrigger -AtLogOn -User "$env:USERDOMAIN\$env:USERNAME")`

**D2. 승인 대기 알림 미발송 — 수정**
watcher v0.2.35의 대기 상세는 JSON인데 알림기는 옛 문장 형식만 읽어 범위 밖 요청의 알림이 나가지 않았습니다. 중복 억제 키도 JSON에서 요청별로 구분되지 않았습니다. 이제 `SCOPE`, `DELEGATION_EXPIRED`, `REVIEW_POLICY`, `REQUEST_FORMAT`, `INVALID_PIN_FORMAT`, `INPUT_OR_TRUST`만 요청당 1회 알립니다. 일시 읽기 실패와 과거 backlog 사유는 보내지 않습니다.

**D3. 게시 재시도 완료·Claude 실행 불가 알림 누락 — 수정**
`UPLOAD_RETRY_COMPLETED`(완료 알림)와 `CLAUDE_AUTH_REQUIRED`가 알림 대상에 없었습니다. 후자는 2026-11-28 CLI 경로 오류 때 알림 없이 멈춘 실제 사례가 있습니다.

**D4. 알림 문구 오류 — 수정**
저장소를 `PRIVATE`로 표기(실제 PUBLIC), 자동 승인 문구의 `USD 1`(현행 정책 3.0) 제거.

수정 파일: 알림기 `notify_reviews.py` (SHA-256 접두 `8ea17bbd` → `4c6511dc` → `99224d97`), `install_notifier_task.ps1`. 각 단계 전 백업, 시험한 사본의 해시 확인 후 교체, 알림 작업만 재시작. watcher 코드·설정·DB·위임·서명 키는 변경하지 않음.
회귀: 알림기 시험 8건 신규(가짜 송신). 1차 수정 전 4 FAIL → 후 6/6 PASS, 2차 수정 전 1 FAIL → 후 8/8 PASS. 전송 실패 재시도·중복 0·과거 기록 재발송 0 포함.

## 현재 대기·잔여 사항

- **`REQ-L1-VIEWER-SKILL-MANAGEMENT-IMPLEMENTATION-R1-20261129` 승인 대기.** `skill_id=l1-workspace-viewer`가 자동 위임 목록(`cowork-review-watcher`, `cowork-dashboard`, `l1-knowledge-updater`) 밖이라 `SCOPE`. 이후의 `IDENTITY_UNREADABLE` 1건은 일시 전송 오류 기록입니다. 읽기 전용 승인 점검 16/16 PASS(상한 USD 3.0, 1회). **서명·실행하지 않음.** 기존에 기록된 대기라 새 알림은 나가지 않습니다.
- 미완료 상태 작업 2건은 재실행되지 않음: Updater R0004(`APPROVAL_EXPIRED`), Source Map Extraction R1(원격에 같은 요청의 결과가 있어 `REMOTE_RESULT_EXISTS`; 11-28 수동 리뷰 결과이며 영수증 없음).
- GitHub 읽기의 `IncompleteRead`/`TransportError`가 간헐적으로 기록됨. 이후 스캔은 정상. 이번에 수정하지 않음.
- 위임 만료 2026-12-16 이후에는 자동 승인이 멈춥니다.
- 이전 G0~G6 기록의 Codex 읽기 범위 보안 문제는 미해결 그대로입니다. ACL·계정·인증은 변경하지 않음.
