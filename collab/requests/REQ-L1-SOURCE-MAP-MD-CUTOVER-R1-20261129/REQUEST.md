---
schema: SKILL_COLLAB_REVIEW_REQUEST_V1
state: SUBMITTED
request_id: REQ-L1-SOURCE-MAP-MD-CUTOVER-R1-20261129
request_revision: 1
project_id: L1-WORKSPACE-RAG-20261111-001
work_id: L1-WORKSPACE-RAG-20261111-001
skill_id: l1-knowledge-updater
package_path: /SKILL-COLLAB/packages/l1_source_map_extraction_pilot_r0004_1129_REVIEW_INPUT.zip
package_file_id: github:REQ-L1-SOURCE-MAP-MD-CUTOVER-R1-20261129
package_rev: l1-source-map-extraction-pilot-r0004
package_sha256: 2f2002ff7afa8b4a22a98f459ecbd92f90ff2bc94ef1e7000cafc9cfdb2e6e38
package_size_bytes: 17270
baseline_package_ref: null
knowledge_refs: []
consumer_profiles: [code-analyzer, l1-channel-recovery, work-ledger-kernel]
reviewer_os: WINDOWS
test_policy: STATIC_ONLY
run_policy_ref: POLICY-STATIC-V1
output_contract: SKILL_COLLAB_REVIEW_RESULT_V1
goal: independent static review of the r0004 Source Map Markdown authority cutover and acceptance requirements
---

# L1 Source Map 추출 파일럿 r0004 독립 리뷰 요청

Windows Claude Code 정적 독립 리뷰 1회를 요청해요. 고정 ZIP의 `L1_SOURCE_MAP_EXTRACTION_PILOT_HANDOFF_r0004_20261129_KST.md`이 대상이며 원문 SHA-256은 `df137fdf0d324b590f0f97e4e16d7a5aa0340925d3b6d8e2627beab5c7bd1ef6`예요. r0003과 Updater r0005는 비교 기준이에요. [리뷰 대상 r0004](https://github.com/wonhwipark/L1Work/blob/d339ec41ae1b100367fafbc3f5cd4f6edfc904d8/handoffs/L1_SOURCE_MAP_EXTRACTION_PILOT_HANDOFF_r0004_20261129_KST.md) · [이전 파일럿 r0003](https://github.com/wonhwipark/L1Work/blob/d3b944c96c667628525f93b8852f5bcdbb4a63ee/handoffs/L1_SOURCE_MAP_EXTRACTION_PILOT_HANDOFF_r0003_20261129_KST.md) · [Updater r0005](https://github.com/wonhwipark/L1Work/blob/7a55251975e7dddb557c7f69f7261101e3654817/handoffs/L1_KNOWLEDGE_UPDATER_QWEN36_ANALYSIS_QUALITY_IMPLEMENTATION_HANDOFF_r0005_20261128_KST.md) · [r0005 실행 참조서](https://github.com/wonhwipark/L1Work/blob/7a55251975e7dddb557c7f69f7261101e3654817/handoffs/L1_KNOWLEDGE_UPDATER_QWEN36_EXECUTION_REFERENCE_r0005_20261128_KST.md)

1. 첫 요청, §2.2·§2.3, §7을 교차 검토해 활성 Reader가 MD를 정본으로 쓰면 진단에서 끝나지 않고 승인된 target에서 Updater·Writer·Reader 전환으로 이어지는지 확인해 주세요. MD가 표시 자료인 경우와 실제 입력 미확인도 반례로 검토해 주세요.
2. G0 읽기 전용과 실제 변경 승인, 여러 모델의 CMake 입력 등록 및 실제 빌드 증거, 재생성 과정의 결정형 근거 판정과 HOLD·재개 지점이 일관적인지 검토해 주세요.
3. 기존 Writer의 create-if-absent, Reader pin, SHA-256·조각 ID, 이전 세대·복구, 공통 저장소의 동시 작성과 실패 처리에 빠진 조건을 찾아 주세요. 기존 저장·조회 구조의 활성화 계약과 대조해 주세요.
4. 정상 경로 증거·Reader 실사용 조각·정확 조회·증분과 기존 pin 보존이 완료 기준으로 충분한지 검토해 주세요. 격리 후보나 MD 대체 읽기로 완료가 잘못 표시되는 반례를 찾아 주세요.

결과는 한국어로 BLOCKING/MAJOR/MINOR와 종합 판정을 작성해 주세요. 각 지적에는 해당 절, 반례, 최소 수정, 담당과 수락 시험을 적어 주세요. 범위는 공개 가능한 설계 원문의 정적 검토예요. 실제 업무 데이터·호스트 접근, 제품 코드 실행, 설정·설치·전환은 리뷰 범위 밖이에요. 결과와 영수증은 같은 요청 ID로 남겨 주세요.
