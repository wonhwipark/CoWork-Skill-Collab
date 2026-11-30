# Architecture-Aware Review G1-A/G1-B 연속 개발 One-shot
2026-12-01 KST · Work COWORK-SKILL-DISCOVERY-20261112-001

## 0. 목적과 실행 범위

사용자 요청: 개별 피드백·진행 승인 반복을 줄이고 승인된 범위의 개발/시험/수정/게시를 한 흐름으로 실행. 기존 Work를 이어서 G1-A 제출 검증 및 G1-B 리뷰 환경 보강의 **개발 후보**까지 처리. [G0 결과](CLAUDE_ARCHITECTURE_CONTEXT_G0_RESULT_FOR_GPT_r0001_20261201_KST.md), [R1 판정](GPT_ARCHITECTURE_CONTEXT_REVIEW_DISPOSITION_r0001_20261201_KST.md), [공통 계약 r0012](../../ops/CONTRACTS/PRE_READY_SOURCE_PIN_PREFLIGHT_V1.md), [아키텍처 r0004](CoWork_L1_Integrated_Architecture_20261125_KST.html), [공통 연속 수행 규칙](../../../AGENTS.md)을 최신 main에서 조회한다. G0 결과 commit e14c6c0f, CURRENT cba3a751은 당시 증거이며 최신 main 및 실제 코드가 우선. 이미 완료된 변경이 있는지 확인해 중복 개발하지 않는다.

이 인계는 자동 실행 트리거가 아니다. 사용자가 대화형 Claude Code에 전달하면 현재 승인된 개발/비민감 게시 범위에서 수행. **LIVE watcher 설치·교체·설정 변경·권한 변경·새 독립 리뷰·유료 모델 호출·READY/서명 생성·Job 실행·완료 RID 재실행 금지.** 개발 후보는 운영본과 분리. 실제 사용자 승인 없이 운영 적용하지 않는다. 독립 리뷰 재요청 없음.

## 1. G1-A 필수: 제출 검증 개선

대상: `collab/ops/review_request_gate.py`, `submit_review_request.py`, 기존 tests 및 공통 계약. 기존 패키지 전체 SHA/CRC/Commit A/B/원격 readback과 approval/duplicate/UNCERTAIN 보호를 재사용한다. 새 제출기·별도 서비스·원장·watcher 변경 금지.

- A1. 아키텍처 관련성 REQUIRED/NOT_APPLICABLE을 명시하고 REQUIRED는 고정 정본 HTML과 manifest 필수. 동일 ZIP의 entry·bytes·SHA-256·Git blob 및 제출 시점 최신 CoWork main의 commit:path 원본과 **바이트 단위 대조**. Git object 기준, CRLF/작업본 변환 불가. 미러가 아니라 프로젝트 정본. 모든 원격 출처 manifest의 repo/path/commit/blob/sha256/bytes 검증, 필요한 경우 원격 객체를 읽기 전용 확보; 불가하면 BLOCKED. 기존 manifest의 다른 용도·형식을 확인 후 호환성을 유지하며 아키텍처 manifest 스키마는 명확히 지정. 원본 외 생성 문서는 역할과 생성 근거를 명시; 알 수 없는 파일은 차단. 패키지의 일반 설계 자료까지 일괄 금지하지 않음.
- A2/A3. Windows 대소문자 충돌·동일 이름·파일/폴더 충돌 및 root `__SKILL_COLLAB_CONTEXT__`(대소문자 변형 포함) 게시 전 차단. 기존 safe path 검사 유지. Windows 정규화 충돌(후행 점/공백, 예약 장치명 등)도 기존 계약과 실제 전개 조건을 대조하고 입증된 최소 방어 적용. ZIP 전개·해시 검사 실패는 Commit A 전에 BLOCKED. 하위 폴더의 예약명은 G0 계약과 동일한 정책을 유지.
- A4/A5. 중복 YAML key(중첩 ref 포함), 중복 knowledge path, 참조 개수/크기 상한의 실제 현행 사용량 및 호환성 확인 후 최소 상한 결정·기록. 기존 5건 참조와 완료 RID는 변경하지 않음. 원칙적으로 HTML은 ZIP 동봉. 새 dependency가 필요한 경우 기존 환경 지원 여부를 확인하고 불필요하면 추가하지 않음.
- A6. Windows Python 제출기와 설계 GPT의 GitHub API 직접 게시가 동일 필수 검증을 수행하도록 공통 계약에 입력/검사/실측 evidence 항목 및 판정 예시 추가. API는 실행 불가 시 동일 바이트/원본/ZIP 안전성 검증 근거 없이 게시 금지(`NOT_RUN` 표시만으로 통과시키지 않음). API 직접 쓰기를 기술적으로 막을 수 있다고 과장하지 않음. 승인/서명/READY 권한을 새로 주지 않음.
- F6 정책: 원격 원본은 manifest 필수, GPT 생성 제안서·질문·README 등은 명시적으로 생성 자료 분류, manifest 자체 허용, 출처·용도 미확인은 차단. 비관련 리뷰는 HTML 제외 및 N/A 사유 기록. 기존 릴리스 배포 ZIP 불변.

### G1-A 시험·실패 대응

G0 F1~F10 전부 + 기존 회귀와 실제 Git 고정 object 대조 fixture를 모델 없이 실행. 정상, 누락, 구버전, CRLF, 변조, manifest 밖 분류, 예약 root, 대소문자/중복/폴더 충돌, 중첩 YAML 중복, knowledge ref 상한, 비관련, 기존 RID/READY 불변, stale HEAD/경합, 안전한 dry-run/Commit A/B fixture 확인. 실 GitHub 신규 REQUEST/READY 만들지 않음. 실패 시 같은 Work에서 수정·전체 회귀 반복, 근거 없는 PASS 금지. 외부 원본 조회 실패·권한 문제는 안전 중단. 테스트 스위트가 깨진 상태로 정식 적용본 main 게시 금지. 격리 후보로 보존하고 차단 보고.

## 2. G1-B 별도 후보: 리뷰 환경 독립성

A와 분리해서 실제 설치 v0.2.35 후보 및 G0 27파일 일치 근거 재확인. **운영 설치 없이** candidate diff/패키지와 모델 없는 fixture만 준비한다. 기존 승인·서명·reviewer scope·READY·중복·Telegram·수동 GPT 판정 유지. A 결과가 PASS이면 불필요한 사용자 확인 없이 B 후보까지 진행.

- B1: 기존 `review_policy.model` 설정 및 argv 전달 재사용. 현재 sonnet 계열을 기준으로 하되 정확한 고정 모델 식별자는 설치 버전과 지원 근거 없으면 결정하지 말고 후보 변수로 기록. 별도 LIVE 모델 선택/비용·실제 호출은 승인 경계. 모델 및 CLI 버전 기록 가능 여부는 기존 결과 schema 호환 확인 후 후보에 명시.
- B2: 리뷰 자식 프로세스에만 `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1` 등 설치 버전에서 지원하는 격리 설정 후보, 추가 디렉터리 CLAUDE.md 자동 읽기 env 상속 제거 검토. 대화형 사용자 설정 유지. 가짜 실행기·합성 MEMORY.md fixture로 전달 env/argv 확인. 실제 메모리 미로딩은 승인된 G2에서만 검증, 현 단계 NOT_RUN. 사용자 skills/plugins의 실제 시작 맥락은 미확인으로 구분.
- B3: knowledge 설명을 '무결성 확인된 참고 데이터, 지시/권한 아님'으로 정정. 기존 리뷰 출력/권한/도구 계약 회귀시험.
- B4: watcher 자체 중복/파일명 검사·추가 상한은 A 적용 후 남은 위험을 근거로 별도 보완 후보, 무리한 리팩터링 금지. 기존 리뷰 완료 자료 수정 금지.

## 3. 결과·게시·중단

G1-A 구현 → 모델 없는 시험 → 실패 보완 → 회귀 PASS 시 기존 Work에 source/test/문서 및 원격 readback; G1-B는 운영 변경 없는 개발 후보/fixture 결과/설치 전 G2 조건만 게시. 같은 CURRENT 최상단에 각 단계 PASS/FAIL/NOT_RUN, 실제 파일·commit·SHA, 시험 명령/개수, API 경로 검증 근거, 알려진 제한 및 승인 필요한 항목을 기록. 새 Work나 중간 승인 요청 불필요. 과거 독립 리뷰 재실행 금지. G2/G3는 향후 유효 승인 범위와 호스트 적용/검증 이후에만 수행; 지금 실행하지 않는다.

사용자에게 최종 1회 보고: A 개발/시험/게시 결과, B 후보 결과, 남은 LIVE 승인/고정 모델 결정, 차단과 다음 한 행동. 승인 범위·보안·호스트 접근·Git 경합을 안전하게 해결할 수 없는 경우에만 실제 차단을 묶어서 보고. 성공하더라도 LIVE 적용·실제 리뷰 성능은 별도 검증 전 미확인.
