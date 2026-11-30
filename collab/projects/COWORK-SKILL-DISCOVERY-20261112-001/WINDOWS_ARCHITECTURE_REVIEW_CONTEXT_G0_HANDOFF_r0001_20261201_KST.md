# Windows Claude Code — 아키텍처 참조 G0 읽기 전용 인계
2026-12-01 KST / 기존 Work COWORK-SKILL-DISCOVERY-20261112-001

## 목적
R1의 실제 관찰과 미확인을 구분하고 최소 변경 여부 결정. [GPT 판정](GPT_ARCHITECTURE_CONTEXT_REVIEW_DISPOSITION_r0001_20261201_KST.md) 및 [R1](../../reviews/REQ-COWORK-ARCH-CONTEXT-REVIEW-R1-20261130/REVIEW_RESULT_1.md), [공통 계약](../../ops/CONTRACTS/PRE_READY_SOURCE_PIN_PREFLIGHT_V1.md) 참고.

1. 실제 실행 중 watcher의 버전·파일 해시, Claude Code 버전과 실행 argv/cwd/추가 디렉터리/허용 도구/permission mode/settings sources/MCP/시스템 프롬프트 추가 옵션을 읽기 전용 확인.
2. env는 지침 및 memory 로딩 영향 항목의 이름과 설정 여부만. 사용자 수준·cwd 상위의 CLAUDE.md, rules/hooks, auto-memory 파일 존재 및 실제 로딩 경로를 확인. 비밀값·설정 원문·메모리 내용 공개 금지. 실행 중 세션 또는 LIVE 설정 변경 금지.
3. 실제 knowledge_refs 파서·commit/hash·크기/개수 상한·누락/불일치·서명 범위·중복키와 예약 폴더 충돌/ZIP 전개/TOCTOU를 근거 파일·함수와 대조. 'trusted reviewer context' 표현이 지시 권한으로 작동할 가능성 평가.
4. 현재 submit_review_request.py와 API 동등 경로에서 HTML 원본 Git object와 ZIP 항목의 blob/SHA-256/bytes 대조 기능 확인. 기존 기능 재사용 우선. gap만 최소 수정 제안 및 fixture 검증 계획 작성. watcher 수정은 필요한 경우만 별도 제안.
5. G0 결과는 PASS/FAIL/NOT_VERIFIED/NOT_RUN, 근거, 최소 수정 범위, 다음 한 행동으로 같은 Work에 보존. 모델·리뷰 재호출, READY·서명·정책·권한·설치 변경, Linux 업무 실행 금지. G1은 격리 fixture(정상/누락/구버전/CRLF/변조/비관련/예약 경로·인젝션/중복), G2는 향후 별도 승인 신규 리뷰, G3 품질·비용 검증. 완료 RID 재실행 금지.

현재 G0는 NOT_RUN. 문서 게시 ≠ 호스트 적용. 실제 호스트 접근권한 없는 경우 정확한 차단만 기록.
