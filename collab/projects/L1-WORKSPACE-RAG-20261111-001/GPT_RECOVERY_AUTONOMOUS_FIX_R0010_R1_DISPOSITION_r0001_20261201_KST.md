# Recovery 자율 실행·로컬 수정 r0010 독립 리뷰 GPT 판정

- Work: L1-WORKSPACE-RAG-20261111-001; RID: REQ-L1-CHANNEL-RECOVERY-AUTONOMOUS-FIX-R1-20261201; 2026-12-01 KST
- GPT_MANUAL_DISPOSITION = ACCEPT_REVIEW_CHANGES_REQUIRED. 설계 방향 수용, r0010 최종 구현 인계 및 제품 수정 단계 보류. 신규 리뷰 요청 없음.
- 원격 관측 snapshot: 2211e8122f75dfd599d569f77d9c8063e1dc4529.
- [리뷰 원문](../../reviews/REQ-L1-CHANNEL-RECOVERY-AUTONOMOUS-FIX-R1-20261201/REVIEW_RESULT_1.md) blob 04ea73315a2732d9a7068d9bc407a3c2d26bd59a; [영수증](../../receipts/REQ-L1-CHANNEL-RECOVERY-AUTONOMOUS-FIX-R1-20261201/RECEIPT_1.md) blob 1364188c1e030e37c4adb41cc3f4b58935041635. REQUEST/PIN/APPROVAL_SIG/READY/DISPATCH_1/RESULT_1/RECEIPT_1 실재 확인. RID/rev 1/package SHA-256 f6730400eec27d7421746d456c5a0a1412a8f8efb3069e34e47f907c3b3ce03f 일치, PIN 및 승인 payload source commit 377a41576881bdab6e3a999bdf053642479e805a, READY와 승인 payload request SHA 일치. receipt ok=true, watcher 0.2.35, processing_key 일치. 원격 dispatch 예약 12/01 00:56 KST. 사용자 전달 호스트 보고: 단발 승인, 완료 01:00, USD0.71, Telegram 전송 수락, 자동 GPT job skipped. 호스트 실측 및 독립 암호학적 서명 재검증 미수행; 실제 보호 경로의 승인 완료 및 결과는 원격 기록/호스트 보고 기준.
- 아키텍처 r0004 CoWork 정본/L1Work 미러 동일 Git blob f66fd8117bfb03185ab6b4cc1bc640b4eee0fd39. 최신 인계 r0008 유지; r0010은 리뷰 후보. 이 판정은 문서 보완 계약이며 실제 구현/운영 승인 아님.

## 1. BLOCKING — 4건 수용
| ID | 판정 및 r0011 필수 변경 | 수락 |
|---|---|---|
| B1 | 외부 신뢰 가능한 사전 승인 정책, 별도 mode/policy 입력, 결정형 plan authorization, scope/anchor/change kind/diff limit/expiry; Recovery 자체 승인 금지. 실제 gate/code-fix 계약 미지원이면 LOCAL_FIX HOLD | 만료/변조/본문 injection/범위 밖/게이트 부재 쓰기 0 |
| B2 | 분석·base·수정 tree content digest, untracked/생성 입력 포함 규칙, dirty 원문 격리, 전용 build root, TU 경로/수정 파일 digest/영수증 결속 및 수정 후 캐시 무효화 | worktree에만 컴파일 오류 주입 시 반드시 FAIL, mtime/크기 동일 변경 탐지 |
| B3 | 생성 맥락 분리된 반례 검토, MODEL_ASSESSED와 참조 검증 분리, PATCH_ONLY/BUILD_PASS/REGRESSION_PASS_NO_REPRO/REPRO_FAIL_TO_PASS. patch 전에 고정된 oracle, 시험 파일 보호 | 무시험/항상 PASS/늦은 보호가 상위 수준 승격 금지; 제품 효과는 별도 |
| B4 | 봉인된 REQUIRED/PROTECTED/IMPOSSIBLE/UNKNOWN 양성·음성 표본 및 사전 합의 판정 하한, 실제 로컬 수정 양성 E2E 1건 이상, 정상 진입점 자율 V6b | always-HOLD stub FAIL, 알려진 필요 후보를 실제 판정/수정/검증/저장 |

## 2. MAJOR — 9건 수용
| ID | 결정 |
|---|---|
| M1 | 개발 수동 업무 GPT→사용자→Qwen, 정식 자율 Recovery 실행, 설치/갱신 자동화를 별도 구분. Recovery가 수정 조율하고 code-fix가 단일 writer. 개발 사본만 수정, 운영 배포 ZIP 미게시. 아키텍처 개정 별도 적용 및 두 저장소 동기화 필요 |
| M2 | 상태×결과×mode 전이표 전수 정의. UNKNOWN/ANALYZE/FAIL/규칙 없음/후보 0건 모두 보고로 종료. NO_CANDIDATE_IN_SCOPE와 NO_RECOVERY 구분 |
| M3 | **모든 후보 V4 선판정 → 공유 파일/symbol/resource/generation 및 의존성으로 Fix Unit 구성 → unit별 V5/V6a → 다음 unit → V6b**. 입력 순서와 무관한 정렬. 독립 branch 동일 base, 결합 효과 미검증. 결합 필요 시 합의된 단일 unit 또는 HOLD |
| M4 | 부작용 전 intent/checkpoint, Work/seed/base/anchor/object/generation 기반 결정형 키, 원자적 락, 참여 provider fingerprint 고정/쓰기 전 재검사. 락 미확인이면 LOCAL_FIX HOLD |
| M5 | worktree는 실행 sandbox 아님. Git hook 통제, 승인 build/test 명령·인자·출력 root, 네트워크/장치/외부 쓰기 격리, 원본 tree/index/refs/config 전후 대조. 격리 불명 명령 NOT_RUN |
| M6 | issue-only 동일 build 관찰 사건·원문 인과·정상 반례 결속, 재현/관찰 근거 수준 부족 시 hypothesis/LOCAL_FIX HOLD. 기존 r0008 timeout 제외 유지 |
| M7 | issue-analyzer analysis-only 및 code-fix local-only/no-shelve 실증. hld-code-implement 초기 writer 제외. 모든 provider의 중첩 실행/원격 부작용 검사. gap을 실제 담당자/재개 조건으로 연결 |
| M8 | 질문/Map 보강 task/Analyzer coverage/run 예산 분리, 상속·합산·결정형 분할, DENIED resource/scope 원문 접근도 금지. B/C 비교 동일 run 예산 |
| M9 | P0 PASS·안전선·정량 이득 동시 충족 시 Map 활성, Updater 기준 준용 여부/지표·표본·반복 사전 고정. PR/issue 각각 필수 provider 기준선, 선택 provider 한 요인씩 ablation. Qwen 단계별 단일 질문·근거량·enum·새 맥락·retry/예산 명시 |

## 3. MINOR — 5건 수용
| ID | 결정 |
|---|---|
| m1 | r0008↔새 enum, r0005 Source Map 우선순위, I0~I6 개발 차수와 D0~D3 진단 구분 |
| m2 | 기존 writer kind/size/fields/Viewer G0, 미지원 로컬 보존 및 l1-cleanup 보존 보호 |
| m3 | checkpoint와 로컬 상태 이중 실패시 이후 쓰기 중단; Converter 호출 시점/재사용 확정 |
| m4 | 업무 인계에서 리뷰 지시 제거, commit 고정 링크/이동 후 링크 검증 |
| m5 | Jira provider 확인, 금지 heap 할당 diff/가능한 AST 검사, 간접 할당/placement new 기존 규정 대조 |

## 4. 공통 제안 판정 및 진행 게이트
- 카탈로그의 local-only/no-shelve, analysis-only, worktree 및 hld-code-implement 부작용은 UNKNOWN/G0로 명시하는 개선 수용. 실제 인터페이스가 없다고 단정하지 않음.
- 아키텍처 정본의 개발/정상 운영/갱신 경로 및 수정 책임 분리 수용. 이번 판정만으로 정본 변경하지 않음.
- AR01~10 정의는 이미 공통 PRE_READY r0012에 존재: 별도 중복 표 생성 불필요. 리뷰어의 HTML 내 ID 부재 지적은 HTML과 계약을 구분해 참조하는 것으로 처리.
- content digest/음성 대조/always-HOLD 실패를 공통 설계 수락 기준 후보로 수용; 이번 Recovery에 우선 적용.
- 읽기 전용 G0(I0) 가능, 업무 GPT는 사용자 수동 전달 방식. r0011 설계 보완 전 최종 업무 인계 및 D4/I4 이후 실제 수정 보류. 제품 코드 수정·스킬 구현/설치·운영 설정·Job·추가 독립 리뷰 미실행.
- NEXT_ONE_ACTION: r0011 통합 마이크로 설계 및 업무 GPT용 실행 지침에 18건을 매핑하고 자체검토. 실제 G0 활성 provider/권한/빌드/저장 경계 확인 후 개발 사본 단계별 구현. 사용자 최초 요청 이후 업무 GPT의 중간 프롬프트·판정 0회라는 목표 유지; 외부 승인 정책은 별도 필수 안전 경계.
