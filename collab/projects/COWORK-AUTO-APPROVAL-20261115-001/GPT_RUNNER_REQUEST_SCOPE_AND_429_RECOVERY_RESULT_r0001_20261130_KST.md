# GPT 판정 Runner 요청 단위 전환·실사용 복구 결과
2026-11-30 KST · 기존 자동 승인 Work · COWORK-DROPBOX-TO-GITHUB-MIGRATION 연계

## 최종 판정
- GPT Runner 요청 단위 구조 수정 및 실제 배포·회귀 PASS. GPT API 실제 429 지속으로 판정 게시 NOT_COMPLETED. 실패 Telegram E2E PASS. 정상 판정/성공 Telegram E2E NOT_RUN.
- API/Telegram 변수는 이번 실사용 로그에서 모두 true 확인. 값 변경·Windows 설정/키/위임/Watcher 변경 없음.
- 신규 Claude 리뷰 0, 기존 리뷰 재실행 0, 실제 GPT API POST 시도 1(응답 HTTP 429, 성공 응답/usage 없음, 과금 여부 불명). 이후 추가 호출 중지. 429 상세 subtype은 허용된 응답 code로 분류되지 않아 UNKNOWN. RPM/TPM, 프로젝트/조직 quota·billing·모델 접근을 실제 API 계정에서 확인해야 함.

## 1. 실제 과거 실패
| Run | 단계 | 실제 로그 |
|---|---|---|
| 45434986752 | Qwen 최초 GPT 판정 | MODEL_CALL_UNCERTAIN_NO_RETRY HTTP_STATUS_429 |
| 45542119638 | Recovery 영수증 게시 | OUTPUT_ALREADY_PRESENT_OR_UNREADABLE |
| 45911664137 | Source Map 영수증 게시 | OUTPUT_ALREADY_PRESENT_OR_UNREADABLE |
| 46129765732 | Viewer 영수증 게시 | OUTPUT_ALREADY_PRESENT_OR_UNREADABLE |
| 46253659411 | MD Cutover 결과 선게시 | CHAIN_NOT_READY_RECEIPT_NOT_OBSERVED |
| 46253661743 | MD Cutover 영수증 게시 | OUTPUT_ALREADY_PRESENT_OR_UNREADABLE |
| 46101168085 | Extraction 수동 결과 게시 | CHAIN_NOT_READY_RECEIPT_NOT_OBSERVED |

기존 L1 Work ONE_CYCLE_CLAIM은 Qwen R1을 소유. 기존 구현의 Work 단위 영속 선점 때문에 다른 RID도 실패. 결과/영수증 분리 게시 직후 대기를 실패로 보고하는 문제 추가 확인. 과거 v0.2.35 최초 판정 및 Qwen의 불확실 claim 삭제/재실행 금지.

## 2. 변경 및 실제 검증
- 70235c8c8a33686b9035f8d3bc08980ee0772d9c: 기존 Work ONE_CYCLE_CLAIM을 신규 생성하지 않고 해당 RID 일치 또는 불명/변조 시만 보호 차단. 정확히 동일한 RID는 모든 revision에서 create-only GPT_API_EXECUTION_CLAIM으로 1회 제한. 다른 명시적 독립 리뷰는 동일 Work에서 각각 실행 가능. 자동 Claude 재리뷰 0. 기존 legacy claim 경로 및 Telegram legacy 검증 호환 유지. 429의 안전한 허용 목록 code만 진단, 원문/헤더/비밀 미출력. [Run 46326738065](https://github.com/wonhwipark/CoWork-Skill-Collab/actions/runs/46326738065) 43/43 PASS. 코드-only push에서 실제 모델 호출 없음.
- 5269d201b1fde48bfbab01cc453b64f5832b9407: 영수증 미게시 push는 WAIT; 회귀시험 성공을 gpt-disposition의 선행 gate로 추가. 기존 workflow를 재사용하는 owner 단일 create-only 복구 plan 파일(정확 RID, REQUEST/review/receipt SHA, revision, ZIP SHA, 최초 판정만)을 추가. 혼합 commit/타인 actor/수정 plan/증거 불일치 차단, 기존 서명·ZIP·receipt·claim 사전검증 유지. 일반 Work 메모/투두는 실행 신호 아님. 실패 Telegram은 현재 run이 만든 request claim을 확인, 기존 활성화 switch를 따르고 별도 create-only failure claim/receipt로 1회만 전송. API 실패 후 자동 재실행 금지. [Run 46327045390](https://github.com/wonhwipark/CoWork-Skill-Collab/actions/runs/46327045390) 47/47 PASS, code-only GPT job success. 로컬 helper 합성 11 PASS는 보조 검증.
- 기존 읽기 전용 --check-cycle-request의 역사적 Work 제한은 보존하되 신규 명시 리뷰 접수의 gate로 사용하지 않음. 기존 Work는 새로 나누지 않음.
- 기존 글로벌 concurrency group, 여러 RID를 포함한 단일 push 자동 처리는 이 변경에서 건드리지 않음; 동시 다건에 대한 실사용 E2E는 NOT_RUN. 정상 성공 Telegram의 실제 전송은 미검증(모의 회귀 PASS).

## 3. 실제 복구 1회
- 최신 완료 REQ-L1-SOURCE-MAP-MD-CUTOVER-R1-20261129를 대표로 선택. 기존 L1 CURRENT에는 이미 r0005 수동 반영 이력이 있어 이번 요청은 자동 Runner 복구 E2E이며 설계 재리뷰·재수정이 아님.
- [고정 복구 plan](GPT_DISPOSITION_RECOVERY_REQ-L1-SOURCE-MAP-MD-CUTOVER-R1-20261129.json), commit 8832b34637895866809121b9f712bc119e999d1b. 원격 REQUEST·review·receipt 바이트 SHA 및 승인 payload 대조, 기존 GPT claim/result 없음. 실제 유효 signature/ZIP/receipt preflight는 Runner가 확인.
- [Run 46327151732](https://github.com/wonhwipark/CoWork-Skill-Collab/actions/runs/46327151732) 2026-11-30 09:09 KST, offline 47 PASS, claim 생성 및 API POST 단계 도달(기존 Work Claim 차단 해소), HTTP 429, GPT disposition 없음, 실패 Telegram job SUCCESS. 로그의 API 및 Telegram switch true.
- [실제 실행 Claim](../../reviews/REQ-L1-SOURCE-MAP-MD-CUTOVER-R1-20261129/GPT_API_EXECUTION_CLAIM.json) · [실패 Telegram 영수증](../../reviews/REQ-L1-SOURCE-MAP-MD-CUTOVER-R1-20261129/GPT_TELEGRAM_FAILURE_RECEIPT.json) state TELEGRAM_SEND_ACKNOWLEDGED. 해당 RID와 Qwen RID는 기존 불확실 실행 봉인. Claude receipt는 기존 원본 그대로.
- Recovery/Viewer/Source Map R2는 이미 L1 CURRENT의 수동 GPT 판정/반영 근거 존재. 다른 미자동판정 사례를 반복 유료 호출할 이유 없음. Extraction R1은 receipt 미존재, 자동 판정 대상 아님. 다른 과거 미판정의 재생성은 API 정상화 후 실제 미판정/최신 relevance/claim 없는 대상만 1회씩 별도 선별. 이번 429 이후 추가 GPT 호출 0.

## 4. 원격 bytes 검증
| 경로 | 크기 B | SHA-256 |
|---|---:|---|
| collab/tools/gpt_disposition_actions.py | 31223 | 276719a8f7489a5fdb264676fbb26db450017f7d0e23a0b2d572c1f933663336 |
| collab/tools/gpt_disposition_telegram.py | 12755 | c6547dd92fe52f3c40de2eb98a2e540d91f08c0d3fb5bc9e6dfa434aa7380a5d |
| collab/tools/tests/test_gpt_disposition_actions.py | 29423 | e1102837ef33fc31a3cfaec2108002da5d8b083bb73c5fa3b1aeca6b651437d2 |
| collab/tools/tests/test_gpt_disposition_telegram.py | 7718 | ce128d45eef2c543a93248b17b1de056a8bdcbd8bdedb124f7628f3cc5a797ef |
| .github/workflows/cowork-gpt-disposition.yml | 7659 | 2e9a28adceb064aaf2057b80e9058ac6cec0ef436a555a9cdc933b439147e50c |
| 복구 plan | 550 | e806dee275a90b2acd72579bdd245b6ff07831e57a294c76e995b3896c91f033 |
| 실제 실행 claim | 676 | 22a26352d67e6f8cde04ec43065634d79f6e5b4144cccd8c3b3817b710395149 |
| 실제 실패 알림 receipt | 428 | 810f97da8f6f6204dded6b3ec33208778982e8c830c9febed2b02737937c9d21 |

## 5. 다음 한 동작
OpenAI API 프로젝트/조직의 실제 usage·quota·billing·rate limit 및 모델 접근을 계정 소유자가 확인해 429 원인을 해소. 이후 아직 GPT 실행 claim이 없는 유효한 최신 리뷰 1건으로 성공 판정+Telegram E2E. 기존 불확실 claim은 절대 삭제/재호출하지 않음. 별도 새 독립 리뷰 NOT_RUN; 이번 수정 자체는 GPT 개발·CI 및 실제 Runner 경로 검증이며 독립 코드 리뷰 완료가 아님.
