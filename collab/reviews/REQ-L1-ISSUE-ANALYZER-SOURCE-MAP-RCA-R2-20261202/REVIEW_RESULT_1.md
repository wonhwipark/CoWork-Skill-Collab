---
schema: SKILL_COLLAB_REVIEW_RESULT_V1
review_id: "REQ-L1-ISSUE-ANALYZER-SOURCE-MAP-RCA-R2-20261202|1|7aade826186dadc9a937385b4d1f356f16eee24cc21cbae6988794c49ff63b76|1"
responds_to_request_id: "REQ-L1-ISSUE-ANALYZER-SOURCE-MAP-RCA-R2-20261202"
responds_to_request_revision: "1"
package_sha256: "7aade826186dadc9a937385b4d1f356f16eee24cc21cbae6988794c49ff63b76"
skill_id: "issue-analyzer"
run_policy_ref: "POLICY-STATIC-V1"
knowledge_refs: []
consumer_profiles: ["code-analyzer", "l1-knowledge-updater", "work-ledger-kernel", "l1-fix-workflow"]
reviewer_os: WINDOWS
review_scope: CODE_REVIEW
test_policy: "STATIC_ONLY"
execution_status: COMPLETED
limitations: ["static review by an automatically started Claude Code process; no package code was executed", "knowledge files were delivered as the REQUEST pinned them; which parts were actually read is reported by the reviewer in the text", "reviewer host is Windows; Linux, in-house LLM and MCP behaviour are not verified by this review"]
---

# 리뷰 결과

# Issue Analyzer r0002 · R2 독립 정적 리뷰

**전체 판정: 조건부 진행.** BLOCKING은 0건이고 MAJOR는 4건, MINOR는 9건이에요.
- G0 읽기 전용 확인은 진행할 수 있어요.
- G1 진입 전에 MAJOR 1~3을 보완하고, 효과 판정(G3)을 고정하기 전에 MAJOR 4를 보완해 주세요.

B1의 설계 본문(§4.1·§5.2)은 R1 요구를 충족해요. 다음 세 경우가 분리돼 있어요.
- 사전에 아는 불일치는 발행 0건이에요.
- 응답에서 처음 발견한 다른 빌드의 행은 OK여도 전부 버려요.
- 같은 빌드에서 Map이 지원되지 않으면 code-analyzer 원문 조회로 대체해요.

남은 문제는 소비자 전달, 대안 목록의 공허한 통과, peer 미확인의 처리, 통계 기준이에요.

## 실제로 읽은 범위

| 범위 | 상태 |
|---|---|
| 아키텍처 r0004 `evidence/CoWork_L1_Integrated_Architecture_20261125_KST.html`의 00, 01, 01A, 02, 03절 | READ. 04~06절과 SVG 세부는 훑기만 했어요. |
| `docs/…r0002…md` 전문(§1~§10) | READ |
| `REVIEW_SCOPE.md`, R1 GPT 판정서, `verification/design_contract_checks.py`, `DESIGN_CHECK_RESULT.txt` | READ |
| Source Map r0005, 실행 참조서 r0005, R1 설계·결과, `SOURCE_MANIFEST.json`, `RECEIPT_1.md` | **PROVIDED_NOT_READ** |

- r0005 §§2, 5.2, 6, 7과 참조서 §§1, 2, 5, 6의 수치(50관계, 4,096 토큰, probe 상한)는 설계 문서의 인용만 읽었어요. 원문과 대조하지 않았어요.
- 해시는 직접 검증하지 못했어요. 읽기 전용 도구만 있어서 계산하지 않았어요.
- 설계 문서 §1의 아키텍처 링크는 commit `1aaa9b8`이에요. R1 판정서의 같은 r0004 링크는 `fdf8f33`이에요. blob 동일성은 GPT나 watcher가 확인해야 해요(m-9).

## 아키텍처 대조(AR01~AR10)

| 항목 | 판정 | 근거 |
|---|---|---|
| AR01/05 운영·Manual | 일치 | 00절 A레인(업무 GPT → 사용자 수동 전달 → Qwen)과 설계 §3, §8이 맞아요. Cron, Job, 자동화는 추가하지 않았어요. |
| AR02/03 책임·재사용 | 일치 | 02절의 "Analyzer는 사실 추출", 01A의 "Source Map 생성은 Updater, 조회는 Reader"가 설계 §3과 맞아요. |
| AR04 소유 | 일치. 단 m-8 | Issue Analyzer가 00~03절 어디에도 명명돼 있지 않아요. 01절은 "Fix Workflow: 이슈 분석/수정"만 적어요. 위치는 추론이에요. |
| AR06/07 인터페이스·권한 | 일치 | 03절·01의 "원본 업무 코드/상세 로그 반출 금지"와 §8 G0 요청의 "원문은 기존 업무 Work에만 보존"이 맞아요. 01A의 Source Map "읽기 전용, 최대 50건, 권한·revision·build 확인"도 §5와 맞아요. |
| AR08/09/10 회귀·검증·범위 | 부분 | 01~03절의 흐름은 보존돼요. 소비자 전파 시험이 없어요(MAJOR-3). |

## R1 지적 14건 판정

| ID | 판정 | 비고 |
|---|---|---|
| B1 | 반영 완료(설계 본문) | 시험·소비자 전파는 MAJOR-3, 세부는 m-2, m-3, m-4. |
| M1 | 부분 반영 | MAJOR-2 |
| M2 | 반영 완료 | §6 (L,V], 열린 경계와 복수 V, T04 |
| M3 | 반영 완료 | §6 규칙 근거와 합성 예시 |
| M4 | 반영 완료 | 경과시간 상한 처리는 m-5. |
| M5 | 부분 반영 | m-1 |
| M6 | 부분 반영 | MAJOR-4. 수정 전 source 고정과 쌍 비교는 반영됐어요. |
| m1 | 반영 완료 | 정규화 튜플 해시와 T08 |
| m2 | 반영 완료 | 다만 m-3(재분석 시 질의 예산). |
| m3 | 반영 완료 | Reader 절단과 소비자 절단을 분리 기록해요. |
| m4 | 부분 반영 | MAJOR-1 |
| m5 | 반영 완료 | G0 조건부로 확인 대기예요. |
| m6 | 반영 완료 | §5.2 MD 대체 금지, T09 |
| m7 | 반영 완료 | §1 "사용자 관찰" 표기 |

## BLOCKING

없음.

## MAJOR

**MAJOR-1 — "알려진 대안"이 비어 있으면 원인 확인이 공허하게 통과해요 (m4).**
- 위치: 설계 §6 "원인 확인" 행, `verification/design_contract_checks.py`의 `confirmation()`.
- 실패 조건: 대안 목록이 `{}`이면 `all({}.values())`가 True라서 확인이 돼요. "알려진 유효 대안"을 누가 어떻게 열거하는지도 설계에 없어요. LLM이 목록을 만들면 빈 목록이나 쉬운 목록을 낼 수 있어요.
- 근거: `confirmation(True, True, True, {})`은 True예요. T10은 `None`과 `{"late-completion": False}`만 시험해요.
- 수정안:
  - 대안 목록은 결정형 규칙 카탈로그(숨은 쓰기, 늦은 완료, 타 Stack 쓰기, 재시도/취소 등)에서 상태·규칙별로 가져오게 하세요.
  - 필수 대안 집합이 비면 "대안 미열거"로 후보 유지하게 하세요.
  - LLM이 낸 대안은 추가만 허용하고 삭제는 허용하지 마세요.
- 검증: `{}`이 빈 필수 집합에서 False가 되는 시험을 T10에 추가해요. LLM이 대안을 빼도 등급이 안 바뀌는 시험도 넣어요.

**MAJOR-2 — peer 미확인이 원인 확인을 막는다는 연결이 없어요 (M1).**
- 위치: 설계 §4.2 마지막 단락과 §6, 하네스 `peer_connection()`.
- 실패 조건: peer가 공유 TX를 쓸 수 있는데 연결 필드가 없으면 그 peer는 미배제 대안이에요. 설계는 "peer 미확인으로 보고하고 분모에 유지"까지만 적어요. 그 미확인이 §6 확인 조건에서 차단 요인이 된다는 문장이 없어요.
- 근거: `peer_connection`의 반환값은 `confirmation()`에 연결돼 있지 않아요. 두 번째 값이 항상 `True`라서 분모 시험은 항진이에요. 설계가 요구한 "동일 거래 ID를 쓴 타 Stack" 반례도 T03에 없어요.
- 수정안:
  - §6에 "공유 자원을 쓸 수 있는 peer가 미확인이면 대안 미배제, 원인 확인 불가"를 명시하세요.
  - T03에 동일 ID·타 Stack 케이스를 추가하세요.
  - `peer_connection` 결과를 `confirmation()`의 입력으로 연결하세요.
- 검증: peer 미확인 + 나머지 조건 충족일 때 확인이 False가 되는지 봐요.

**MAJOR-3 — B1의 빌드 미확인·강등이 소비자(보고서·Workflow·Kernel)에 전달되는지 시험이 없어요.**
- 위치: 설계 §4.1 마지막 문장("보고서 소비 계약까지 전달되는지 검사"), §6 마지막 단락, T10, `machine_report()`.
- 실패 조건: l1-fix-workflow가 부록의 `candidate`를 읽을 때 "빌드 미확인 가설"인지 "일치 빌드 후보"인지 구분할 필드가 없어요. 사람이 읽는 보고서에서는 문구가 빠질 수 있어요.
- 근거: `machine_report(state, evidence, contract)`에는 build 상태나 등급 상한 필드가 없어요. T01~T10 어디에도 소비 측 검증이 없어요. 합성 시험은 `decide()`의 내부 결정만 봐요.
- 수정안:
  - 부록 필드에 `build_binding`(confirmed/unconfirmed/conflict)과 `grade_cap`을 필수로 두세요.
  - 값이 없거나 `unconfirmed`면 소비자가 확정으로 취급하지 못하게 하세요.
  - Kernel 증거에 붙는 새 로컬 ID가 기존 evidence ID 체계와 충돌하지 않는지 G0에서 확인하세요.
- 검증: build 미확인 입력으로 생성한 보고서와 부록 모두에 `unconfirmed`가 나타나는지 봐요. 부록 없는 Workflow에서는 사람이 읽는 보고서에 같은 표시가 있는지 봐요.

**MAJOR-4 — 확대 기준이 표본 크기에 비해 통계적으로 약해요 (M6).**
- 위치: 설계 §9 표본·확대 기준.
- 실패 조건:
  - 양성 30건에서 "재현율 +5%p"는 쌍 1.5건 차이예요. 잡음과 구분되지 않아요.
  - 유형별 반증 5건에서 "탐지율 100%"의 단측 95% 하한은 약 55%예요. 5건 모두 통과해도 안전성을 말할 수 없어요.
  - "재현율·정밀도가 유지"의 허용 오차가 정의돼 있지 않아요.
- 근거: 정상·반례 10건 0 오확정의 상한 25.9%는 맞아요(1 − 0.05^(1/10)). 같은 방식을 유형별 5건에는 적용하지 않았어요.
- 수정안:
  - 쌍 비교는 McNemar 같은 쌍 검정이나 쌍 차이의 신뢰구간으로 정의하세요.
  - 5건·10건 표본의 결과는 "확대 근거"가 아니라 "파일럿 지속 허용"으로만 쓰세요.
  - "유지"의 허용 폭을 사전 확정하세요.
- 검증: 사전 등록 문서에 분모, 검정법, 허용 폭이 있는지 봐요.

## MINOR

- **m-1 (M5):**
  - 모델이 낸 ID를 파싱하는 규칙(정확 일치, 단일 토큰, 복수 ID 거부)이 설계에 없어요. 하네스는 정확 일치만 해요.
  - 조사 후보의 설명이나 이름에 로그·코드 원문 문자열이 섞이면 다시 주입 경로가 돼요. ID는 불투명 값으로 하세요.
  - 모델의 서술문 안에 "원인 확정" 같은 주장이 있어도 현재는 "증거 ID와 등급"만 검증해요. 서술문의 등급어 금지나 출력 스키마 제한을 넣으세요.
- **m-2 (B1):**
  - 제한 없는 STALE/CONFLICT는 §5.2에 처리가 없어요. §5.2는 "범위가 제한된" 경우만 대체 조회를 허용해요. 나머지는 Map 사용 중단과 원문 대체 여부를 명시하세요.
  - 응답에 build 라벨이 없거나 행 단위로 build가 섞이면 불일치로 취급한다는 문장이 필요해요. 하네스는 pin 전체 동일성만 봐요.
  - 버린 다른 빌드의 행은 모델 입력과 보고서에 내용을 싣지 말고 메타(건수, 사유)만 남기세요.
- **m-3 (m2/B1):** 다른 빌드 응답을 받아 질의 한 번을 소진한 뒤, "올바른 빌드로 재분석"은 새 묶음이에요. 이때 질의 예산을 새로 주는지 이월하는지 불명확해요. "새 묶음·새 예산, 이전 응답은 연결 기록만"으로 못박으세요.
- **m-4 (B1):** 하네스 `capture_build`는 생산자와 구간을 보지 않아요. 한 캡처에 attested 빌드가 둘이면 전부 `None`(차단)이 돼요. 설계가 요구한 구간 분리(재시작·빌드 전환)는 시험되지 않았어요. "attested"가 헤더인지 해시 결속 영수증인지도 모델에 없어요.
- **m-5 (M4):** `remaining_seconds > 0`만 보고 5분 경과 상한이 호출 도중 초과할 수 있어요. 호출별 타임아웃을 min(잔여 시간)으로 하세요. 2차 호출의 "후보를 구별할 때만" 조건은 시험되지 않았어요.
- **m-6:** 합성 하네스는 설계의 결정표를 다시 코딩한 것이에요. 실제 구현의 PASS 근거가 아니에요. 설계도 이를 밝히고 있어요. `DESIGN_CHECK_RESULT.txt`에 스크립트 SHA-256이 없어 로그와 스크립트가 결속되지 않아요.
- **m-7:** 합성 예시와 T04·T05는 이름이 같은 단일 시나리오예요. 서로 비교할 수 없는 두 V를 둔 `transition_interval` 시험이 하나뿐이에요.
- **m-8 (AR04):** Issue Analyzer가 아키텍처 00~03절에 없어요. 02절의 역할 카드를 추가하는 안은 아래 공통 지식 제안에 적었어요.
- **m-9:** 설계 §1은 commit `1aaa9b8`, R1 판정서는 `fdf8f33`을 같은 r0004로 링크해요. 요청이 준 blob `f66fd81`과 SHA-256 `275d0695…`로 GPT 쪽에서 한 번 정리하세요.

## 직접 읽은 것과 패키지의 주장

- **직접 읽은 것:** 위 표의 READ 파일 전부예요. 하네스 분석은 코드를 읽고 손으로 추적한 결과예요.
- **실행하지 않은 것:** 하네스는 실행하지 않았어요. 읽기 전용 도구만 있어서 "11 tests OK"는 패키지가 보고한 로그예요. 제 PASS가 아니에요.

## 판단에 쓴 consumer profile

- **code-analyzer:** 좁은 probe 호출이고 계약 변경이 없어요. 20파일/단계와 빌드 입증 후 사용이에요.
- **l1-knowledge-updater:** Map은 Reader로 같은 pin을 읽기만 해요. 쓰기나 갱신은 없어요.
- **work-ledger-kernel:** 새 로컬 증거 ID와 선택 부록이 걸려요(MAJOR-3).
- **l1-fix-workflow:** 후보와 확정의 구분이 전달돼야 해요(MAJOR-3).

## 미검증

- 실제 활성 Issue Analyzer, 파서, code-analyzer, Reader/ACL, tokenizer, Qwen 동작
- Linux, 업무 호스트, MCP 동작
- Source Map r0005와 참조서 원문의 수치 대조
- 모든 해시와 `SOURCE_MANIFEST.json`
- 하네스의 실제 실행
- 아키텍처 04~06절의 상세

## 공통 지식에 대한 수정 제안(적용은 GPT가 결정)

1. 아키텍처 02절 역할 표에 "Issue Analyzer: 증상·관측 위반·원인 후보·원인 확인 등급의 결정형 판정, 수정 지시는 생성하지 않음"을 추가하세요.
2. "빌드 결속 필수, 미확인이면 원인 확인 0건·가설 표시"를 공통 계약에 넣으세요. Source Map, code-analyzer, Workflow가 같은 필드(`build_binding`, `grade_cap`)를 쓰게 해 주세요.
3. 리뷰 계약에 "같은 r0004를 가리키는 commit이 둘 이상이면 blob 동일성을 기록한다"를 추가하세요.
4. 효과 시험의 "0건은 0/n과 단측 95% 상한으로 보고"를 공통 규칙으로 올려 주세요.
