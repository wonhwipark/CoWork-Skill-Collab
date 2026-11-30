---
schema: SKILL_COLLAB_REVIEW_REQUEST_V1
state: SUBMITTED
request_id: REQ-COWORK-ARCH-CONTEXT-REVIEW-R1-20261130
request_revision: 1
project_id: COWORK-SKILL-DISCOVERY-20261112-001
work_id: COWORK-SKILL-DISCOVERY-20261112-001
skill_id: cowork-context-design
package_path: /SKILL-COLLAB/packages/cowork_architecture_context_review_r0001_1130.zip
package_file_id: github:REQ-COWORK-ARCH-CONTEXT-REVIEW-R1-20261130
package_rev: cowork-architecture-context-review-r0001
package_sha256: 784d76a867cf1ae7c50a4d57900a68c7af402e67788fef70af071479363d98af
package_size_bytes: 68101
baseline_package_ref: null
knowledge_refs: []
consumer_profiles: [cowork-review-watcher, windows-claude-code]
reviewer_os: WINDOWS
test_policy: STATIC_ONLY
run_policy_ref: POLICY-STATIC-V1
output_contract: SKILL_COLLAB_REVIEW_RESULT_V1
goal: independent review of architecture context loading and quality in automated Claude Code reviews
---

# 운영 아키텍처 기반 독립 리뷰 개선 R1
사용자 명시 요청: Claude Code 본인이 실제 리뷰 맥락 참조 최적 방법을 독립 검토. 고정 ZIP의 REVIEW_PROPOSAL.md 및 evidence 원본과 SOURCE_MANIFEST.json을 읽고 7개 질문에 답할 것. HTML 원본은 ZIP 내 직접 포함; knowledge_refs 빈 값은 기존 기능 비교 대상. 입력 commit fa9f80df17816eb5cb8757a8d3c5675d087acd2a. ZIP 6개, 68101 bytes, SHA-256 784d76a867cf1ae7c50a4d57900a68c7af402e67788fef70af071479363d98af. 정적 리뷰만 허용. 실제 호스트/운영 설정/설치/네트워크/추가 모델 실행 금지. 보호 signer의 현재 scope 승인 필요. 다른 skill_id로 우회 금지. REQUEST/PIN 게시 자체는 실행 승인 아님. 결과·영수증 동일 RID에 게시.
