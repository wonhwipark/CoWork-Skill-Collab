# L1 Cleanup 동작 콘셉트 및 개선 상세 설계 r0001
2026-12-03 KST · 기존 Work COWORK-SKILL-DISCOVERY-20261112-001 · DESIGN_REVIEW_CANDIDATE. 목표 v0.13.8, 운영 설치·실제 삭제·배포 미실행.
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
G0 최신 원본/설치본/기존 실사용 보고 비교하여 누락·미삭제 원인 분석. G1 기존 r0002 후보 검토·통합 라우팅 및 OS별 인벤토리. G2 기존 승인/격리/복구/삭제 계획과 실제 연결; report 호환. G3 신규+전체 회귀 및 실패 보완. G4 실제 양 OS read-only dry-run, 전후 비교 및 보고 품질. G5 승인된 최종 ZIP(목표 v0.13.8) VERSION/manifest/hash/설치·rollback/CRC/경로·민감정보 검증, 기존 ZIP 유지, L1Work 루트 게시·원격 readback. 운영 실제 삭제/설치는 별도 승인.
T01 일반 한 번에 네 영역·특정 요청 범위 유지. T02 Windows/Linux 표준/custom/원격 경로 및 접근 오류. T03 중첩 temp/cache/중간 파일 누락/보호 포함 폴더. T04 symlink/junction/reparse/mount/hardlink/case/path escape. T05 프로세스·업데이트 락/UNKNOWN/TOCTOU. T06 DB/auth/config/workspace/Work/Knowledge/Evidence/rollback. T07 중복 원본 한 개 유지/receipt 불일치 보호. T08 계획 변경·만료·미승인·권한 실패. T09 합성 격리/복구/purge 승인 및 부분 실패. T10 실제 free delta 및 동일 볼륨 격리 0. T11 기존 전체 회귀/예약·보고 호환. T12 양 OS read-only 실제 호스트 및 이전 결과 비교. 현 상태 모두 신규 통합시험 NOT_RUN.
연관 스킬은 원칙적 변경 없음. skill-updater 활성/rollback 정보가 기존 인터페이스로 입증 불가할 때만 검토. log-analyzer receipt 연계 별도. autotask-builder/skillsilent/Viewer/Kernel 기존 동작 유지. 업무 스킬에 CoWork 서비스/경로/인증 의존성 주입 금지.

## 6. 독립 리뷰 질문
정적 리뷰로 (1) 원본 기본 audit/policy-audit 및 개별 명령 계약·누락 가설 타당성 (2) 기존 엔진 재사용 및 r0002 후보 적합성 (3) 재귀 디렉터리·활성·보호·권한·OS 경계 (4) 정리 후보에서 실제 승인/격리/삭제 연결 및 free delta (5) DB/예약/기존 승인 회귀 (6) 구현 단계/시험/배포 gate (7) 운영 구조·책임·데이터 소유/Manual·Automation 및 AR01~10 관련 항목을 평가. BLOCKING/MAJOR/MINOR별 파일/함수·반례·최소 수정·수락시험, 최종 ACCEPT/ACCEPT_WITH_CORRECTIONS/CHANGE_REQUESTED. 실제 읽은 자료와 검증/미확인 명시. 동봉 원본 ZIP은 안전하게 정적 읽기만 하고 스크립트/삭제/설치/Job 실행 금지. 추가 리뷰·모델 호출·운영 설정 변경 금지.