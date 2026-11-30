# CoWork Codex Plus 기반 자동 최종 판정 — Windows 통합 원샷 인계
2026-11-30 KST · 기존 Work COWORK-AUTO-APPROVAL-20261115-001
상태: DEVELOPMENT_NOT_FOR_DEPLOYMENT · GPT 측 candidate 및 기존 paid job 차단 검증 완료. Windows 통합/LIVE 미검증.

## 목표와 사용자 최신 결정
모바일 ChatGPT에서 기존 "협업 클로드리뷰 요청해줘" 한 번 → GitHub 고정 REQUEST/ZIP/PIN → 기존 Windows watcher 보호 승인/READY → Claude 독립 리뷰/receipt → 같은 Windows의 Codex CLI(ChatGPT Plus 인증) → GPT 최종 판정/receipt → 기존 Telegram 완료 알림. 모바일에는 CLI 설치 불필요. PC/Watcher/로그인/구독 포함 사용량 가용이 전제.
별도 OpenAI API 과금 0이 핵심. 구독 포함 한도 소진 시 보류, 추가 크레딧/유료 리셋/업그레이드/API fallback 자동 실행 금지. 12월부터 ChatGPT/Codex 공유 사용량 정책 적용 가능성도 고려. 별도 Claude 요금 체계는 기존과 동일.
사용자 Billing 화면은 Free trial 잔액 0, 결제 설정 안내 및 11월 지출 0을 표시. 기존 API 키가 같은 계정인지 직접 미확인. 정확한 429 subtype은 UNKNOWN이나 이 경로를 유지하기 위해 결제를 요구하지 않는다.

## 1. GPT가 완료한 변경
- commit d5099a202d0df5e34c3d41c1a7c66f2ae43bf8e4: `.github/workflows/cowork-gpt-disposition.yml`의 유료 gpt-disposition Job을 명시적으로 false gate. 기존 코드·Claim·영수증 및 CI 유지, 설정 변수/Secret 값은 수정하지 않음. [Actions 46379777040](https://github.com/wonhwipark/CoWork-Skill-Collab/actions/runs/46379777040)에서 offline-selftest 57 PASS (기존 47 + 신규 10), gpt-disposition SKIP, telegram-smoke SKIP. 이번 변경 실제 Claude/Codex/OpenAI API 호출 0. 이전 Run 재실행 금지.
- `collab/tools/codex_disposition_backend.py`: 개발 후보. 외부 자동 실행 entrypoint 없음. OS 환경 allowlist, ChatGPT login mode check, 강제 chatgpt auth/OpenAI provider, 사용자 설정 무시, fresh isolated workdir, read-only/never/ephemeral, stdin 프롬프트, 기존 JSON Schema, JSONL 단일 완료 턴/사용량 검증, 도구 이벤트/잘못된 JSON 거부, 예외 재호출 금지. 실제 model field 미확인 처리. 원격 claim·Windows 권한 격리·사용량 정책·스케줄·게시·알림은 통합자의 책임.
- 기존 `gpt_disposition_actions.py`의 `preflight`, `package_inputs`, `approval_check`, `legacy_work_claim_check`, `create_only`, `response_schema` 재사용. API call_once는 로컬 경로에서 호출 금지.
- 실제 원격 bytes 대조 (고정 commit):
| path | bytes | SHA-256 |
|---|---:|---|
| collab/tools/codex_disposition_backend.py | 10162 | 94ea0a23e9174f14244609435bd9b5b01ea9229e1db52a3233ee41c9391ca70e |
| collab/tools/tests/test_codex_disposition_backend.py | 6157 | 1baa1cdb724eb926643f10401cb08ba9240c414ffbe713183424adf168c5c076 |
| .github/workflows/cowork-gpt-disposition.yml | 8000 | eb936e6d9d45f94c9a1f8b3e9bf1f8c8948ec433e2ab4a626a25f02da3e08473 |

## 2. Windows Claude Code 원샷 수행 (동일 Work, 실제 호스트)
G0. 현재 설치 v0.2.35의 실제 orchestrator/transport/state_store/Notifier·Task·DB·provider·정책을 read-only 확인. 기존 GitHub watcher가 완료 receipt를 확정한 실제 함수/재시작 후 미처리 회수 지점을 찾는다. v0.2.26 당시 별도 notify_reviews.py가 패키지 notify_events와 연결되지 않았던 보고가 있으므로 실제 설치본 확인 없이 연결을 가정하지 않는다. 기존 API Job SKIP readback 및 진행 중/queued old run 없음 확인. 가능한 권한 범위에서 COWORK_GPT_API_ENABLED=false로 설정하고 readback, 과거 Workflow run 재실행 금지. 변수 변경 권한 없으면 source false gate는 유지하고 차단 보고. 기존 DB/WAL/SHM·설치 트리·Task·설정 백업, 해시/복원 검증. 신규 watcher/DB/서비스 만들지 않음. Claude LIVE provider github 유지.

G1. 보호된 실행 계정의 실제 Codex 버전·native exe 경로·파일 해시·`codex login status`, `codex exec --help` 확인. 사용자 계정과 예약 작업 실행 계정 일치 또는 보호된 전용 OS 계정 내 정상 ChatGPT Plus 로그인 필요. 필요시 사용자가 PC 또는 공식 device auth에서 직접 로그인(로그인 정보/토큰 수집·공유 금지). 현재 계정에 추가 크레딧/자동 구매/유료 리셋 사용 없이 포함 사용량만 사용되는지 확인; 기계적으로 검증할 공식 수단이 없으면 계정 소유자의 설정 확인 전 LIVE 보류. 이미 사용 가능한 모델만 실제 확인하여 합리적 중간 추론 모델 1개 지정, 기본 medium은 후보값. API 모델 이름을 그대로 가정하지 않음. CLI 옵션/status 출력 호환성 확인; 불일치 시 fail-closed. CLI 설치/업데이트가 필요하면 승인 범위 확인.

G2. 기존 보호된 worker/Task 체계 내 GPT 후속 처리 hook 구현. Codex child OS 격리: signer/GitHub/Telegram/기타 비밀·회사 자료·상위 프로젝트 지침 접근 금지, 보호된 Codex auth 저장소를 모델 도구가 읽거나 내보낼 수 없도록 실제 sandbox/ACL 격리, 제어된 PATH/exe/dependency, MCP·hooks·plugins·도구 네트워크 비활성 실제 확인, 전체 프로세스 트리 제한·종료(Job Object 등), bounded stdout/stderr. 후보의 read-only/이벤트 사후 검사만으로 비밀 보호 PASS 금지. 적절한 격리 불가능 시 LIVE=BLOCKED_SECURITY. Windows 설치본에 GitHub 비밀을 Codex에 전달하지 않음; GitHub/Telegram write는 Python 보호 프로세스에서만. Codex의 OAuth 토큰을 GitHub Secret, 환경변수 로그, PUBLIC에 올리지 않음.

G3. 기존 receipt 완료 관측에서 같은 RID 단위 1회. 활성화 기준 snapshot 이후 신규 완료 또는 별도로 선별한 승인된 미판정 RID만 후보; 과거 전량 backlog 자동 실행 금지. preflight의 실제 서명·ZIP·REQUEST·receipt·처리키·dispatch 대조와 공개 허용 범위 검증, 기존 Work 수동 판정/공식 handoff 이력 대조. 기존 GPT_DISPOSITION, GPT_API_EXECUTION_CLAIM 또는 legacy ONE_CYCLE_CLAIM이 동일 RID 소유/불확실이면 차단. 특히 Qwen R1 및 MD Cutover R1의 429 claim 봉인. 로그인/사용량/설정 확인은 claim 전에 수행하고 launch 직전 재확인. 현재 canonical `collab/reviews/<RID>/GPT_API_EXECUTION_CLAIM.json` 이름은 공통 create-only 원자 예약 경로로 보존(legacy API도 동일 경로). backend=CODEX_CHATGPT_SUBSCRIPTION, claim_scope=REQUEST_ID, exact rid/rev/ZIP sha/processing key, frozen snapshot, 실제 prompt sha(기존 판단 지시+untrusted evidence 전체 bytes), model/version/host execution ID, state=CLAIMED_CALL_MAY_OCCUR_NO_AUTO_RETRY. create-only 원격 readback 성공한 단일 owner만 launch. 이미 claim 존재하면 실행 금지. 호출 전 실패/호출 불확실/출력 오류 구분, 실행 후 불확실은 hold; 자동 재시도/API fallback 0. Python에서 모델 호출 전에 실제 prompt 고정하고 불변 claim과 대조. 후보 run_claimed는 검증된 claim을 받는 라이브러리일 뿐 단독 실행 진입 아님.

G4. 결과 contract: 기존 `GPT_DISPOSITION.json` 경로, 기존 판정 5개 enum, rid/rev/sha/processing key/work_id/input_sha/claim_path/판정 및 지적별 근거 유지. 명시 backend, CLI version, requested model, actual model 확인된 경우만 기재, thread ID, 실제 turn usage; API response_id를 조작하지 않음. 기존 Dashboard는 identity/판정 필드를 읽는 것을 원문 확인했으므로 동일 위치 재사용. GPT_DISPOSITION schema backend 확장 및 기존 API V1 호환은 소비자 테스트 필요. 기존 Actions Telegram 검증기는 github_run_id·API response_id에 의존하므로 그대로 Codex 결과를 끼워 넣지 말고 실제 설치 Notifier에 local execution ID/claim/result bytes 일치 검증 분기만 최소 추가. 상태/receipt 원격 create-only/readback, 결과 게시 실패는 보호된 local result 보존 후 게시만 재시도. 성공·실패 각각 canonical notification claim/receipt로 중복 방지(기존 GitHub 실패/성공 영수증 보존). 모바일 Telegram에는 RID, 판정/차단 사유, GitHub 링크만 전달; 결과 조회는 기존 대화에서 가능. 알림 실패가 모델 재호출을 유발하면 안 됨.

G5. 개발/실제 Windows 격리 시험: 기존 전체 회귀 및 신규 backend CI 57건 재실행, fake CLI로 완료/동일 RID 경쟁/legacy claim/다른 RID 동일 Work/receipt 미도착/주입/secret env/실제 샌드박스/구독 한도·login 실패/timeout/하위 프로세스/JSON 오류/게시 실패 복구/Telegram 중복/재시작/동시 GitHub old API 차단. 별도 보호된 synthetic minimal Codex 실행 1회는 현재 사용자의 구독 기반 통합 검증 범위에서만; 실제 계정 포함 사용량과 isolation 확인 후, 추가 비용 가능성 있으면 실행하지 않는다. token/로그 원문 공유 금지. 별도 독립 리뷰와 설치 승인이 기존 계약에서 확인되지 않으면 후보까지만, 리뷰 요청 반복/유료 실행 금지. 실제 Windows 설치·정상 최종 판정+Telegram E2E는 승인된 활성화 이후 유효한 신규 완료 리뷰 또는 기존 미판정·unclaimed·미수동 판정 1건에서만. 적합한 RID 없으면 다음 실제 요청까지 검증 대기, 테스트용 유료 Claude 리뷰 신규 생성 금지.

G6. 검증된 후보를 기존 ZIP 버전 규칙 및 SHA/크기/CRC, 기존 버전 보존. 백업·복구·단일 후속 provider 확인 후 허용된 범위만 LIVE. Windows 호스트 상태, 실행 계정 인증 방식(비밀 미기재), 실제 구독 사용량 가용/유료 fallback 0, 실제 실행 ID·result/receipt/Telegram, 변경 파일·commit·hash, 미검증·다음 행동을 같은 CURRENT와 상세 결과에 게시. GPT가 실제 결과를 대조하여 판정. 설치 불가면 Claude watcher 유지 + 모바일 수동 GPT 판정 임시 경로. rollback도 API 자동 재활성화 금지.

## 공식 근거 (2026-11-30 확인)
- https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan (구독 로그인, 사용량 제한)
- https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-usage-limits (12월 통합 사용량)
- https://developers.openai.com/codex/noninteractive (exec JSONL, structured output)
- https://developers.openai.com/codex/cli/reference (login status, flags)
- https://developers.openai.com/codex/auth (강제 로그인 방식)
