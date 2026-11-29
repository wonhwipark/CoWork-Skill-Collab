---
schema: SKILL_COLLAB_REVIEW_REQUEST_V1
state: SUBMITTED
request_id: REQ-L1-VIEWER-SKILL-MANAGEMENT-IMPLEMENTATION-R1-20261129
request_revision: 1
project_id: L1-WORKSPACE-RAG-20261111-001
work_id: L1-WORKSPACE-RAG-20261111-001
skill_id: l1-workspace-viewer
package_path: /SKILL-COLLAB/packages/l1_viewer_skill_management_implementation_r0001_1129_REVIEW_INPUT.zip
package_file_id: github:REQ-L1-VIEWER-SKILL-MANAGEMENT-IMPLEMENTATION-R1-20261129
package_rev: l1-viewer-skill-management-implementation-readiness-r0001
package_sha256: b41a0778a9d6b3390905272c85f70eb0d7db8ff7b46136ab04a0748875c63485
package_size_bytes: 56254
baseline_package_ref: null
knowledge_refs: []
consumer_profiles: [l1-workspace-viewer, skill-updater, job-list, work-ledger-kernel]
reviewer_os: WINDOWS
test_policy: STATIC_ONLY
run_policy_ref: POLICY-STATIC-V1
output_contract: SKILL_COLLAB_REVIEW_RESULT_V1
goal: independent static review of Viewer Operations Skill Management implementation-readiness plan and r0002 design
---

# Viewer 운영 관리 스킬 관리 — 구현 방안 독립 리뷰 R1

같은 Work `L1-WORKSPACE-RAG-20261111-001`에서 기존 **설계 R1**(REQ-L1-VIEWER-SKILL-MANAGEMENT-DESIGN-R1-20261128, REVISE)을 재실행하지 않고, **보완 설계 r0002 + 구현 준비 인계 r0001 + Linux G0 요청**에 대해 Windows Claude Code 독립 정적 리뷰 1회를 요청합니다.

## 고정 입력 ZIP
- 주 검토: `L1_VIEWER_SKILL_MANAGEMENT_IMPLEMENTATION_READINESS_r0001_20261128_KST.md` — 15260 B, SHA-256 `ad0aef4809f32db957a21b5bf9cf8aafbd3c17cded012cada1b709b60247f52f`.
- 설계 근거: `L1_VIEWER_OPERATIONS_SKILL_MANAGEMENT_DETAILED_DESIGN_r0002_20261128_KST.md` — 32849 B, SHA-256 `99cc4c13ff9917b4c147958b5ca2ff130b96b89f41f60c7a1d972b29a908d23b`.
- G0 절차: `L1_VIEWER_SKILL_MANAGEMENT_LINUX_G0_READONLY_REQUEST_r0001_20261128_KST.md` — 4048 B, SHA-256 `6c5244f177fd50dc0a5276f8f3c698c1ee8c46b9edbef5ef1f6f5842a6f92904`.
- 검토 계약: `INDEPENDENT_REVIEW_GUIDE_r0001.md` — ZIP 안의 질문·판정·시험 기준.

## 필수 검토
1. R1 BLOCKING B1~B3의 설계 반영과 UI/adapter 구현 단위 일관성; 서버 ACL·주체 변경·캐시 파기·schema/identity 충돌·fail-closed.
2. 최신 Run·영수증 revision/digest 결속, 설치/활성/공개 버전 분리 및 시도 상태 오판 방지.
3. 기존 Viewer 메뉴·Source Map·Knowledge·Recovery·Write guard, 병렬 stream, 활성 build 분기, 롤백·기존 기능 회귀.
4. Linux G0 증거 확보 전 합성 fixture UI 개발 범위와 실데이터 HOLD; A_REUSE / B_PROVEN_GAP / HOLD의 실제 결정 가능성.
5. SM-01~SM-26 수락시험의 반례·증거와 권한/정보유출/비읽기 호출/타 원천 충돌/성능 누락.

최종 결과는 한국어로 종합 ACCEPT / ACCEPT_WITH_CHANGE / REVISE / HOLD와 BLOCKING/MAJOR/MINOR별 원문 위치·반례·최소 수정·담당·시험·다음 한 행동. G0/실제 코드/활성 Linux 미확인 범위를 반드시 명시.

**운영 경계:** 이번 입력에는 코드 ZIP/회사 소스가 포함되지 않습니다. 별도 구현·호스트 접근·설치·테스트·Job 실행·새 승인·비용/모델 호출 자동 허용이 아닙니다. 정식 signer의 실제 승인/READY·중복·정책 검증 뒤에만 Claude 리뷰 수행 가능. 단순 REQUEST는 실행 권한 아님.
