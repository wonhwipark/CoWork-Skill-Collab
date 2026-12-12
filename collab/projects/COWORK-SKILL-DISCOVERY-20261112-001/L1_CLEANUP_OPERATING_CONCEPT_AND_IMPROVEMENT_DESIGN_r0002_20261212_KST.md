# L1 Cleanup 동작 콘셉트 및 개선 상세 설계 r0002
2026-12-12 KST · 기존 Work COWORK-SKILL-DISCOVERY-20261112-001 · GPT ACCEPT_WITH_CORRECTIONS / 설계 보완본. 목표 v0.13.8(최신 릴리스 재확인 후 확정), 운영 설치·실제 삭제·배포 미실행. r0001 고정 리뷰 입력은 변경하지 않는다. 아래 §7~10은 r0001의 가설·실행 계약·시험·리뷰 상태에 우선하는 현행 상세 설계 및 판정이다.
## 1. 배경 및 AS-IS
사용자 실제 관찰: 일반 정리 요청에 로그는 나오지만 OpenCode/VS Code 저장 데이터가 누락되고 실제 확보량이 작음. 스킬 폴더 하위 임시 파일·폴더가 다수 잔류. Windows와 Linux 동시 지원 필요.
기준 원본 wonhwipark/L1Work@b8de42975297d32cdfe1595c88a1e91b83fd8310, l1-cleanup_v0_13_7_1120.zip, blob f0a0924e448226facf12dbfec9e764eb72172661, SHA-256 a1a2daf42bb079bd7531ce73376f014dff9a2b4218bbd73c99a64be50d90f2f2, 216672 B. 기존 57 entries, 이전 직접 추출 정적 확인. 설치본 및 미삭제의 직접 원인·실제 용량은 미확인.
| 기존 기능 | 원본 근거 | 개선 검토 |
|---|---|---|
| 기본 audit | scripts/l1_cleanup.py L4194~4211 default_roots, scan_general_cleaner, discovery_scan, log_root_scan, dedupe, write_reports | 별도 진단 미연결 여부 및 누락 원인 확인 |
| IDE | ide_cleanup.py/ide_storage_cleanup.py, folder-audit/ide-audit/ide-clean | 기본 명령 통합, 로컬·원격 및 이전 설치 발견 |
| OpenCode | opencode-audit/clean, opencode-db-audit/plan/prune/vacuum | DB 및 캐시 사용량, 기존 안전 계획 연결 |
| Skill artifacts | skill_artifact_cleanup.py, v0.13.6 SKILL.md, audit/quarantine/restore/purge | 기존 .claude/skills 경로 및 명시 캐시/임시 확장자 중심 제한, 등록 경로·재귀 발견 보완 |
| 보호/보고 | v0.13.7 Linux opt-in process_guard, Windows 기존 idle guard, 기존 승인/격리/복원·system-health | 활성/UNKNOWN, 경로 이탈, 실행 실패·실효성 |
기존 OpenCode event replay/동기화 이력 소실 위험과 DB 백업/검증/별도 승인 유지. 완료 TXT는 성공 receipt+입력·최종 보고서 hash 일치; 자동 receipt 연계 미구현. 원본은 동봉. 이전 r0002 인계는 신규 격리 합성 12/12 PASS 보고, 기존 통합/Windows/실제 삭제 NOT_RUN. 이번 리뷰에서 검증한 결과로 승격 금지.

## 2. TO-BE 콘셉트
일반 자연어 “정리 가능한 항목 검토해 줘” → 로그 + OpenCode + VS Code + 전체 등록/발견 스킬 폴더 자동 read-only inventory → 대상별 경로·coverage·size·age·provenance·활성·보호 판정 → 통합 HTML/JSON과 큰 용량 순위 → 기존 안전 엔진을 이용한 승인 가능 계획 → 사용자 범위/위험 승인 → 기존 격리/삭제/복구 → 실제 전후 용량·실패·제외 보고. 명시적인 --root/특정 대상 요청은 해당 범위 유지. 일부 실패 시 나머지 계속, PARTIAL/UNKNOWN 표시. 단순 후보 탐색·격리만으로 실효성 성공 금지.
기존 audit 및 수동 policy-audit 진입·SKILL.md 자연어 라우팅 최소 확장 검토. scheduled-clean 및 기존 승인/정책 불변. 중복 삭제 엔진/DB/서비스 신설 금지. 기존 기능 REUSE→CONNECT→입증된 gap만 EXTEND.

## 3. 개선 아이템
| 우선순위 | 영역 | 요구 및 판단 |
|---|---|---|
| P0 | 통합 탐색 | 일반 요청에서 네 영역 자동 진단, 등록 경로·표준 경로·사용자 지정 경로 검증 및 누락 표시 |
| P0 | 스킬 재귀 탐색 | 하위 tmp/cache/build/test 중간 산출물, 중단/실패 잔류, 중복/구버전 식별. 생성자·나이·재생성/완료 근거·활동·보호 확인; 이름만으로 삭제 금지 |
| P0 | 안전·실효성 | 실제 canonical path, identity, fingerprint, 활성/락, 사용자 승인·유효기간 재검증, 실제 free bytes delta |
| P1 | OpenCode | OS별 홈·XDG/등록 경로의 데이터/캐시/로그/DB 진단, 기존 DB 전용 audit/plan과 연결. session/auth/config/DB/WAL/SHM 보호; DB 직접 삭제 금지 |
| P1 | VS Code | Windows APPDATA/LOCALAPPDATA·사용자 확장, Linux XDG/home/.vscode-server, remote/Insiders 별도 탐색 가설; 실제 설치·환경 변수 우선. 오래된 로그/명시 cache 후보, 서버/확장 이전 버전은 사용/호환/복구 검증 후 승인. workspaceStorage/globalStorage/프로필/설정 보호 |
| P1 | 보고 | 대상별 총/후보/보호/실패·부재·미확인·큰 항목·세부 링크, 실제 확보량/제외 사유 |
| P2 | 정책 | 기존 사용자 승인/보존/예약 계약 재사용, 새로운 자동 삭제 범위 확장 금지 |
스킬 경로는 등록·활성·표준·사용자 지정 및 원본 repo/설치 복사본 구분. 스킬 실행 코드/SKILL.md/config/reference/source/data/업무 Work/Knowledge/Evidence/복구용 rollback 보호. 폴더에 보호·불명확 파일 하나라도 포함 시 통째 삭제 금지. Windows case/junction/reparse와 Linux symlink/mount, canonical root/하드링크 중복·경로 이탈·다른 사용자/볼륨·ACL 방어. 무단 권한 상승 금지. root 발견 실패/부재/미지원/접근 불가/부분 스캔 구분. scan budget·timeout·누락 subtree 표시. 사용자 정책을 우선하며 30일·이전 버전 2개 보존은 검토 제안이지 현행 사실/승인 아님.

## 4. 실행 계약
Inventory item: domain/root identity/relative path/type/logical bytes/allocated bytes(지원 여부)/age/provenance/protection/activity/fingerprint/reason/proposed action. PROTECTED, SAFE_CANDIDATE(기존 정책/근거 충족), REVIEW_REQUIRED, ACTIVE, UNKNOWN, BLOCKED, ABSENT, PARTIAL 구분. 임시 이름만 있는 항목 REVIEW_REQUIRED. plan은 대상·bytes·위험·재생성/복구·승인·유효기간·revision 고정. 실행 직전 경로, identity, mtime/size/hash, process 상태 재검증. TOCTOU 최소화, 변경/불확실 fail-closed. DB 전용 동의/백업/스키마/무결성 보호. 격리 manifest 및 원복/별도 purge 승인 유지. 부분 실패는 실제 결과와 잔류 경로, 다음 승인 가능한 조치 제시.
보고는 논리/할당/추정 reclaim과 실제 확보량 구분. 동일 볼륨 격리는 확보량 0 가능. 볼륨별 before/after free bytes, 외부 쓰기 영향과 실제 delta, 대상별 성공/실패/skip과 이유. 중복 root/dir aggregate/hardlink의 과대 계산 방지. KPI=coverage, 안전 계획 bytes, 실제 freed bytes, 처리율, 오탐/누락, 실패 원인. 업무 원문·민감 경로·토큰/로그 내용 외부 게시 금지.

## 5. 구현 및 수락 기준
G0 최신 원본/설치본/기존 실사용 보고 비교하여 누락·미삭제 원인 분석. G1 기존 r0002 후보 검토·통합 라우팅 및 OS별 인벤토리. G2 기존 승인/격리/복구/삭제 계획과 실제 연결; report 호환. G3 신규+전체 회귀 및 실패 보완. G4 실제 양 OS read-only dry-run, 전후 비교 및 보고 품질. G5 승인된 최종 ZIP(목표 v0.13.8) VERSION/manifest/hash/설치·rollback/CRC/경로·민감정보 검증, 기존 ZIP 유지, L1Work의 현행 승인된 공개 배포 위치(2026-12-10 GitHub Releases 전환 확인) 게시·원격 readback. 운영 실제 삭제/설치는 별도 승인.
T01 일반 한 번에 네 영역·특정 요청 범위 유지. T02 Windows/Linux 표준/custom/원격 경로 및 접근 오류. T03 중첩 temp/cache/중간 파일 누락/보호 포함 폴더. T04 symlink/junction/reparse/mount/hardlink/case/path escape. T05 프로세스·업데이트 락/UNKNOWN/TOCTOU. T06 DB/auth/config/workspace/Work/Knowledge/Evidence/rollback. T07 중복 원본 한 개 유지/receipt 불일치 보호. T08 계획 변경·만료·미승인·권한 실패. T09 합성 격리/복구/purge 승인 및 부분 실패. T10 실제 free delta 및 동일 볼륨 격리 0. T11 기존 전체 회귀/예약·보고 호환. T12 양 OS read-only 실제 호스트 및 이전 결과 비교. 현 상태 모두 신규 통합시험 NOT_RUN.
연관 스킬은 원칙적 변경 없음. skill-updater 활성/rollback 정보가 기존 인터페이스로 입증 불가할 때만 검토. log-analyzer receipt 연계 별도. autotask-builder/skillsilent/Viewer/Kernel 기존 동작 유지. 업무 스킬에 CoWork 서비스/경로/인증 의존성 주입 금지.

## 6. 독립 리뷰 질문
정적 리뷰로 (1) 원본 기본 audit/policy-audit 및 개별 명령 계약·누락 가설 타당성 (2) 기존 엔진 재사용 및 r0002 후보 적합성 (3) 재귀 디렉터리·활성·보호·권한·OS 경계 (4) 정리 후보에서 실제 승인/격리/삭제 연결 및 free delta (5) DB/예약/기존 승인 회귀 (6) 구현 단계/시험/배포 gate (7) 운영 구조·책임·데이터 소유/Manual·Automation 및 AR01~10 관련 항목을 평가. BLOCKING/MAJOR/MINOR별 파일/함수·반례·최소 수정·수락시험, 최종 ACCEPT/ACCEPT_WITH_CORRECTIONS/CHANGE_REQUESTED. 실제 읽은 자료와 검증/미확인 명시. 동봉 원본 ZIP은 안전하게 정적 읽기만 하고 스크립트/삭제/설치/Job 실행 금지. 추가 리뷰·모델 호출·운영 설정 변경 금지.

## 7. 사용자 결정 — OpenCode 14일 보존 정책 (P0)
- 2026-12-12 사용자 지시: 2주 전 정보 정리. 직전 대화가 DB의 오래된 event 정리 기능이므로 범위는 기존 OpenCode event prune 기능으로 한정한다. session/message/part/event_sequence, 인증·설정, DB 파일 자체와 WAL/SHM, 복구 백업은 보존한다. 세션 전체 삭제·자동 예약 삭제·보호 약화의 승인으로 해석하지 않는다.
- 기본 정리 계획은 기존 7일 idle 기준에서 14일(14×24시간)로 변경하고 기존 정책 파일 및 명시적 승인 계약과 연결한다. 명령 예시: `opencode-db-plan --idle-days 14`. CLI 옵션 존재는 기존 v0.13.7 SKILL.md 이전 정적 열람 근거이며 실제 설치본에서 G0 확인. cutoff는 계획 시점 UTC 기준으로 고정한다. 14일 미만 활동/현재 및 최신 세션/시간 불명/실행 중/스키마 미확인 보호. 개별 event timestamp를 신뢰성 있게 확인할 수 있으면 14일 미만 event도 제외; 없으면 검증된 세션 최종 활동과 기존 관계 계약으로만 판정하고 개별 event 날짜 보증 금지. 최근 활동 여부 불명확하면 제외. 14일 경계/시간대/정확히 14일/최근 이벤트 반례 시험. 기존 더 엄격한 보호 조건은 유지한다. 임의로 14일보다 짧은 정책을 적용하지 않는다.
- 일반 통합 audit가 기존 DB 읽기 전용 진단 및 14일 계획을 연결하고, 대상 row 수/추정 payload/DB 크기/제외 이유/백업 필요 공간/위험을 보고. 실제 prune은 사용자에게 해당 고정 계획·event replay 및 동기화 이력 손실 위험을 고지하고 기존 별도 명시 승인, OpenCode 전체 종료, DB/WAL fingerprint 및 30분 계획 유효성, 원본 백업과 검증, 지원 스키마, 무결성·충분한 공간 검증을 통과해야 한다. 기존 prune 및 VACUUM 흐름 재사용. DB 작업은 batch/transaction 단위 안전 규칙 유지, 기존 더 엄격한 게이트 유지. 승인 요청과 실제 모델/호스트 실행 별개. 운영 데이터 삭제 NOT_RUN. 백업 자동 삭제 금지.

## 8. R1 지적에 대한 GPT 판정 및 필수 보완 (구현 전)
독립 리뷰 [결과](../../reviews/REQ-L1-CLEANUP-CROSS-PLATFORM-DESIGN-R1-20261203/REVIEW_RESULT_1.md), [영수증](../../receipts/REQ-L1-CLEANUP-CROSS-PLATFORM-DESIGN-R1-20261203/RECEIPT_1.md), [요청](../../requests/REQ-L1-CLEANUP-CROSS-PLATFORM-DESIGN-R1-20261203/REQUEST.md), [READY](../../requests/REQ-L1-CLEANUP-CROSS-PLATFORM-DESIGN-R1-20261203/READY.md). 조회 snapshot f3b2d9e333fd264525ae2eec73401b5d03b25d89. 결과 blob 09133fe597aac2a6f2f8f7448c7096e30e06e1d5; 영수증 blob 5cf5d44ebd4e1f049fbe58729c532e1f2077ba1e. RID/rev1/ZIP SHA-256 45c45bc8e07ee3fe207311ad8f6507d3d06ac149f8e4d4f4b61cb7471880fca5 일치, execution_status=COMPLETED, receipt ok=true/watcher 0.2.36(해당 실행 보고). 서명 파일 존재 확인, 독립 암호학적 서명 검증 미실행. 리뷰 자체는 정적 설계 ACCEPT_WITH_CORRECTIONS, BLOCKING 0, MAJOR 5, MINOR 6. GPT도 설계 보완 후 수용. 원본 ZIP·후보 ZIP·아키텍처 HTML 실제 내용은 리뷰어 미열람 또는 확인 불가, AR01~10 미검증. 코드/구현/배포 승인으로 승격 금지. 이전 합성 12 PASS는 개발자 시험 이력이며 독립 시험 아님.

| ID | GPT 결정 | r0002 필수 반영 및 완료 기준 |
|---|---|---|
| M1 | 수용 | G0에 기존 명령→발견 대상→누락 및 직접 원인(미연결/경로/필터/권한)→REUSE/CONNECT/EXTEND 매핑표 필수. 기존 audit/provider가 이미 스캔한 canonical root를 독자 중복 스캔하지 않음. T01 호출 수/중복 및 기존 명령 결과 비교. |
| M2 | 수용(안전 보강) | 아래 §9 상태→계획 계약. 보호 파일 혼합 폴더는 파일 단위 후보만; REVIEW_REQUIRED는 항목별 승인만으로 보호·UNKNOWN 해제 불가. 기존 적격 조건 입증 및 재분류 후 별도 실행 승인. T03 혼합 폴더 원본 보존. |
| M3 | 수용(측정 한계 명시) | EST_RECLAIM/QUARANTINED_BYTES/MEASURED_FREED 분리. 격리 후 및 purge/VACUUM 후 동일 볼륨 free bytes 재측정. Windows OS 지원 할당 크기/클러스터 기준, Linux st_blocks×512(지원 시), 희소/압축/하드링크 때문에 추정 한계 명시. 외부 쓰기·측정 실패는 UNKNOWN, 음수/0/양수 delta와 실제 처리 결과 별도. T10 모의 측정 함수. |
| M4 | 수용 | 링크/reparse/junction을 lstat 또는 OS 동등 방법으로 판별 후 따라가지 않고 기록→root 내 realpath/identity→mount/volume 경계→Windows case 정규화→하드링크 중복 및 보호→파일 재귀. 경계/권한 불명확하면 skip/UNKNOWN. 실행 직전 동일 검증. T04 링크 밖 파일 크기/plan 제외. |
| M5 | 수정 수용 | 일반 독립 항목 identity/fingerprint/락/시간 불일치 시 해당 항목 fail-closed·skip 및 이유. plan 만료/무결성/승인/공통 root·정책 불일치는 전체 중단. 기존 엔진이 batch 전체 차단을 요구하면 그대로 유지(특히 DB transaction 및 원본 quarantine 사전 검사); 무리하게 부분 실행으로 약화하지 않음. T05/T08 수정·교체·락·만료·공통 변조 및 batch 보호. |
| m1 | 수용 | G0 scheduled-clean 호출 graph 확인. T11 기존 예약 대상·출력·정책 변경 전후 동일(동적 필드 정상화), 수동 inventory와 분리. |
| m2 | 수용 | 기존 정책 우선, 일반 로그 30일/구버전 2개는 제안에 불과. OpenCode 14일은 이번 명시 사용자 요구로 구분. |
| m3 | 수용 | r0002 등록 policy 순서 오류는 후보 코드 자체의 결함 수정이며 원본 결함으로 확정하지 않음. |
| m4 | 수용 | 로컬 사용자 전용 보고서 접근 제한, 일반 화면/공유용 HTML·JSON 경로 마스킹; 원본 실행 계획에는 경로/identity 정확성 유지 및 접근 제한. 토큰·원문 외부 게시 금지. |
| m5 | 수용 | 합성 fixture의 사람이 확정한 정답 목록 대비 precision/recall·보호 오탐 0 기준; 실제 호스트 표본은 사용자/담당자 검증, 미확인 정답은 지표에서 분리. |
| m6 | 수용 | 리뷰 완료와 G5 배포·설치·운영 효력 별도. 현행 공개 Releases 위치 및 최신 원본 재확인 후 승인된 ZIP 게시. |

공통 리뷰 개선 제안: (1) 원본 ZIP 핵심 코드·SKILL.md·manifest를 고정 bytes/해시/경로에 결속한 평문 추출본 동봉 권고 수용, (2) 원본 HTML 그대로 보존하고 별도 줄바꿈 발췌/AR_INDEX를 출처·생성물로 명시 수용, (3) 인벤토리→계획 계약, (4) 확보량 3종 용어는 본 설계에 우선 적용. 전역 계약 변경·추가 유료 리뷰는 이번 판정 범위 밖이며 신규 REQUEST/READY 없음.

## 9. Inventory→Plan→Execute 상세 계약
| 상태 | 허용 동작 |
|---|---|
| SAFE_CANDIDATE | 기존 정책·활성·보호·fingerprint·근거를 충족하면 고정 plan으로 변환 가능. 실제 실행은 승인된 기존 절차만. |
| REVIEW_REQUIRED | 검토·추가 근거 수집만. 개별 명시 승인과 적격성 재검증 후 SAFE_CANDIDATE 재분류. |
| PROTECTED / ACTIVE / UNKNOWN / BLOCKED | 계획 변환 및 실행 금지, 이유 표시. |
| ABSENT / PARTIAL | 상태 및 누락 subtree 보고. 미탐색 항목 plan 금지; 독립 확인된 안전 항목만 기존 엔진 기준으로 처리. |
기본 plan은 파일 단위 경로·root/identity·size/hash/mtime·근거·정책 revision·승인·유효기간 고정. 디렉터리 단위는 모든 descendant를 완전 탐색하여 전원 안전/동일 보호 정책/동일 범위임을 증명하고 기존 엔진에서 지원할 경우만 허용. 혼합 보호/UNKNOWN/부분 탐색이면 디렉터리 통째 실행 금지. 계획 자체는 read-only inventory와 별도. 실행 시 §8 M4/M5 검사. 실제 결과는 항목별 및 batch별 상태 기록. 외부 쓰기 영향이 확인되거나 원인 분리 불가하면 MEASURED_FREED=UNKNOWN 및 원시 delta 참고 표시; 실제 delta 양수만으로 특정 cleanup 기여량 보증 금지.
G0 이후 구현자는 기존 함수/스키마/CLI를 대조하여 매핑·시험 evidence를 남긴다. 새 G1 착수 전 M1 매핑표와 상태·측정·경계·승인 계약에 대한 원본 대조가 필수. 문서 반영 완료와 실제 시험 통과는 구별한다.

## 10. 현재 상태 및 다음 행동
R1 완료/설계 판정 ACCEPT_WITH_CORRECTIONS/사용자 14일 정책과 지적 11건 설계 반영. G0 실제 설치·원인 분석, 통합 구현 및 전체 회귀, Windows/Linux 호스트 시험, 실제 삭제, 배포 NOT_RUN. 원본 v0.13.7 공개 Release(12-10 전환) 보존. 다음 한 행동: 호스트 접근 가능한 개발 환경에서 G0 원본·설치본·누락/실효성 매핑 확인 → 기존 경로 재사용/연결 → r0002 구현·시험. 독립 리뷰의 원본·후보·AR 확인 미완료는 별도 리뷰 입력 개선 후 유효한 추가 리뷰 요청이 있을 때 검증. 이번 사용자 요청은 결과 판정 및 정책 설계 반영이며 운영 삭제/설치/재리뷰를 수행하지 않는다.
