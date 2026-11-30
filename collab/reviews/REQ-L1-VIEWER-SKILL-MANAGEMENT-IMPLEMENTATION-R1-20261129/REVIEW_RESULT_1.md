---
schema: SKILL_COLLAB_REVIEW_RESULT_V1
review_id: "REQ-L1-VIEWER-SKILL-MANAGEMENT-IMPLEMENTATION-R1-20261129|1|b41a0778a9d6b3390905272c85f70eb0d7db8ff7b46136ab04a0748875c63485|1"
responds_to_request_id: "REQ-L1-VIEWER-SKILL-MANAGEMENT-IMPLEMENTATION-R1-20261129"
responds_to_request_revision: "1"
package_sha256: "b41a0778a9d6b3390905272c85f70eb0d7db8ff7b46136ab04a0748875c63485"
skill_id: "l1-workspace-viewer"
run_policy_ref: "POLICY-STATIC-V1"
knowledge_refs: []
consumer_profiles: ["l1-workspace-viewer", "skill-updater", "job-list", "work-ledger-kernel"]
reviewer_os: WINDOWS
review_scope: CODE_REVIEW
test_policy: "STATIC_ONLY"
execution_status: COMPLETED
limitations: ["static review by an automatically started Claude Code process; no package code was executed", "knowledge files were delivered as the REQUEST pinned them; which parts were actually read is reported by the reviewer in the text", "reviewer host is Windows; Linux, in-house LLM and MCP behaviour are not verified by this review"]
---

# 리뷰 결과

# 독립 정적 리뷰 결과: REQ-L1-VIEWER-SKILL-MANAGEMENT-IMPLEMENTATION-R1-20261129 rev 1

## 종합 판정: **REVISE** (문서 보정 수준)

- 방향은 타당합니다. 서버 전송 전 권한 집행, 실데이터 HOLD, 설치·활성·공개 분리, 실행 판정 소유권 유지가 문서에 반영되어 있습니다.
- 다만 최신 실행 결속, 인증 범위 결속, G0 판정표에 반례가 남아 있습니다.
- **지금 가능한 작업:** 신규 파일 범위의 합성 UI(화면·CSS·합성 데이터·안전 출력·링크 정책)
- **보류할 작업:** 결속 정규화 로직은 B-1 보정 후 확정합니다. 실데이터 연결은 B-2·B-3 보정과 G0 증거 전까지 HOLD입니다.
- **확인 상태:** G0, 실제 코드, 활성 Linux는 모두 **미확인**입니다.

파일 약칭
- **DESIGN** = `L1_VIEWER_OPERATIONS_SKILL_MANAGEMENT_DETAILED_DESIGN_r0002_20261128_KST.md`
- **READY** = `L1_VIEWER_SKILL_MANAGEMENT_IMPLEMENTATION_READINESS_r0001_20261128_KST.md`
- **G0REQ** = `L1_VIEWER_SKILL_MANAGEMENT_LINUX_G0_READONLY_REQUEST_r0001_20261128_KST.md`
- **GUIDE** = `INDEPENDENT_REVIEW_GUIDE_r0001.md`

### R1 지적 및 요청 항목별 대응

| 항목 | 문서 대응 | 남은 지적 |
|---|---|---|
| R1 B1 서버 접근통제 | 원칙은 반영 | B-3, M-3 |
| R1 B2 이전값 파기 | 부분 반영 | B-2 |
| R1 B3 데이터 계약 | 부분 반영 | M-2, M-3, M-4 |
| 최신 실행·영수증 | 부분 반영 | B-1, M-5 |
| 기존 기능·병렬·롤백 | 대체로 반영, 함수 수준은 미확인 | m-1, m-2 |
| 합성 개발과 HOLD | 방향은 타당 | M-6 |
| A/B/HOLD 결정 가능성 | **현재 문구로는 일관되게 결정하기 어려움** | B-3, M-1, M-8 |
| SM-01~26 | READY §7에 26개 모두 배치됨 | M-6, M-7, m-3 |

---

## BLOCKING

### B-1. 최신 시도와 영수증 결속 규칙으로는 오판을 막지 못함
- **위치:** DESIGN §5 의사 스키마(L133–139), 요약 상태·사유(L146, L155), 판정 순서(L160–163)
- **반례**
  1. 결속 키가 host/namespace/skill/job/run이고 **시도 식별자(attempt_id)가 없습니다.** Runner가 같은 run_id로 재시도한다면, 1차 시도의 SUCCESS 영수증이 2차 시도에 결속됩니다. 실제 재시도 의미는 G0 확인 대상입니다.
  2. 최신 시도가 FAILED이고 영수증이 없으면, L163은 "미확인 또는 진행 중"만 허용합니다. 실패가 `실패·차단` 목록에서 사라질 수 있습니다.
  3. L162는 실행 판정과 영수증의 대조를 요구하지만 `latest_receipt.value`에는 **결과 필드가 없습니다.** 시도와 영수증의 결과·digest가 서로 다를 때의 규칙과 사유 코드도 없습니다.
  4. L162의 "버전 또는 digest 결속"은 버전명만 일치하고 digest가 없을 때 결속으로 볼지 정하지 않습니다. 활성본이 UNKNOWN일 때의 판정도 없습니다.
- **최소 수정**
  - `attempt_id`를 추가하거나, 원천이 "시도마다 고유 run_id"를 보장함을 G0 조건으로 둡니다.
  - 영수증에 `receipt_result`를 추가합니다.
  - 세 축을 분리합니다. ① 원천 실행 상태(FAILED·RUNNING은 영수증이 없어도 보존), ② 증거 결속(BOUND / MISSING / MISMATCH / UNBOUND), ③ 활성본 일치.
  - "검증된 성공"은 세 축이 모두 충족될 때만 표시하는 진리표를 추가합니다.
  - 결과·digest 상충 사유 코드를 추가합니다.
- **시험:** SM-06·SM-23에 같은 run 재시도, 영수증 없는 FAILED, 시도 SUCCESS와 영수증 FAILED, digest 상충, 활성본 UNKNOWN fixture를 추가합니다. 성공 오표시 0건과 실패 누락 0건을 확인합니다.
- **담당:** GPT(설계), Viewer 담당(정규화), Job-list/Runner(원천 의미)
- **G0 의존:** 원천 의미는 G0-06에 의존합니다. 진리표는 지금 작성할 수 있습니다.

### B-2. 인증 범위를 판별할 키가 계약에 없고, 일시 장애 시 보존이 무기한 가능
- **위치:** DESIGN §3(L63–69), §5 스냅샷(L87, L123)
- **반례**
  1. 다른 탭에서 사용자 A가 B로 바뀌었고 두 사용자의 workspace·host 별칭이 같습니다. 현재 탭에 이벤트가 없으면 generation이 유지되고 `scope`도 일치하므로, A의 데이터나 늦은 응답이 통과합니다. L69는 "현재 인증 범위" 일치를 요구하지만 `scope`에는 주체나 권한 세대가 없습니다.
  2. 권한 회수 직후 503이나 timeout이 반복되면 새 권한 판정을 받을 수 없습니다. L66의 "권한이 여전히 유효"를 증명할 방법이 없고, TTL도 미정(L117)이라 보호 데이터가 계속 남을 수 있습니다.
  3. 로그인 HTML(200), redirect, 미지의 오류 코드가 일시 장애나 UNKNOWN으로 분류되면 이전 값이 유지됩니다.
  4. L65의 "거절 범위" 제거는 세션 무효(401)에도 부분 파기로 구현될 수 있습니다.
- **최소 수정**
  - 모든 응답에 서버가 발급한 불투명 `authz_context_id`와 만료 시각을 둡니다.
  - G0에서 이를 제공할 수 없으면, 모든 조회 실패에서 파기하고 탭이 숨겨지거나 복원될 때는 먼저 가린 뒤 재검증합니다.
  - 401은 전체 파기합니다.
  - 분류할 수 없는 응답은 거절로 취급합니다.
- **시험:** SM-08·SM-21에 "같은 scope의 사용자 교체", "회수 후 연속 503", "200 로그인 HTML", "미지 오류 코드"를 추가합니다. DOM·메모리의 이전 데이터 0건을 확인합니다.
- **담당:** GPT, Viewer 담당, 기존 서버 담당
- **G0 의존:** G0-03·04·07. 합성 단계에서도 fail-closed 기본값은 구현할 수 있습니다.

### B-3. A_REUSE / B_PROVEN_GAP / HOLD 판정 조건이 문서마다 다르고 빈틈이 있음
- **위치:** DESIGN §6(L183–187), READY §4(L53–55)·§9(L115), G0REQ(L14–15, L28–32)
- **반례:** 제한 계정이나 비로그인 비교가 `NOT_RUN`인데, 서버 코드만 읽고 `server_scope_enforcement=PROVEN`으로 회신합니다. 필드도 충분합니다. READY L55의 HOLD 사유(집행점·빌드 호환·무부작용)에는 허용/거절 비교, 캐시·저장 계약, 완전성이 없어 A_REUSE가 가능해집니다.
- **근거**
  - DESIGN의 A 조건(L185)에는 무부작용과 빌드 호환이 없습니다.
  - READY의 A 조건(L53)에는 빌드 호환이 명시되어 있지 않습니다.
  - `PROVEN`의 충족 기준이 어디에도 없습니다.
  - G0REQ에는 **A/B/HOLD의 정의 자체가 없고**, 접근 불가 시 HOLD만 있습니다(L35). 설계서가 없는 로컬 Agent는 판정할 수 없습니다.
- **최소 수정**
  - 판정표 하나를 만들어 세 문서에 같은 내용으로 넣습니다.
  - A 조건: G0-01·02·03·04·07의 필수 항목 PASS, 무부작용, 빌드 호환, 필수 필드 충족.
  - B 조건: 같은 선결 조건에 더해 확인된 결손.
  - 필수 항목에 FAIL·UNKNOWN·NOT_RUN이 하나라도 있으면 HOLD.
  - `PROVEN`은 같은 빌드와 관찰 범위에서 집행 위치와 허용·거절·비로그인 응답이 모두 확인된 경우로 정합니다. 해당 구성에 없는 주체 유형은 그 근거를 기록합니다.
  - 비교에는 기존 계정만 쓰고 새 계정·권한 생성은 하지 않습니다.
  - G0REQ 회신 표에 G0-01~07 ID를 붙입니다.
- **시험:** 각 G0 항목을 하나씩 NOT_RUN으로 바꾼 모의 회신이 모두 HOLD가 되는지 대조합니다. SM-26과 연결합니다.
- **담당:** GPT
- **G0 의존:** G0 수행 **전에** 고쳐야 합니다.

---

## MAJOR (비차단, 해당 단계 전 보정 권장)

### M-1. "읽기 경로 한 개"와 여러 원천의 필수 필드가 충돌
- **위치:** G0REQ L6·L16–17, DESIGN L181–186, READY L54·L57
- **반례**
  - 선택한 경로에 최신 시도 정보가 없지만 다른 기존 경로가 제공하는 경우, B_PROVEN_GAP으로 판정되어 불필요한 서버 확장이 생깁니다.
  - 반대로 두 경로를 합치면서 한 경로의 ACL 증명을 다른 경로에도 적용할 수 있습니다.
  - 대표 스킬 1개의 UNKNOWN만으로는 "필드 미지원"과 "그 스킬의 값 없음"을 구분할 수 없습니다.
- **최소 수정:** 주 경로 1개를 추적하고, 결손 필수 필드마다 기존 경로 후보의 유무를 기록합니다. 추가 경로는 각각 ACL을 증명합니다. B는 "기존 제공 경로 없음"이 확인된 뒤에만 선택합니다. 결손은 응답 스키마 수준의 근거로 판정합니다.
- **시험·담당:** SM-20과 G0 회신 대조, GPT·업무 영역 담당. **G0 의존:** 예.

### M-2. 데이터 계약이 요구된 화면과 시험을 표현하지 못함
- **위치:** DESIGN L74–79, L88–93, L97–109, L115, L123–139, L227
- **반례**
  - "이전 성공 이력"(SM-06, L79)과 "최근 실행 페이지 이동"(SM-16)이 필요한데, 계약에는 `latest_attempt`와 `latest_receipt`만 있습니다. 이력 목록, cursor, 총계가 없습니다.
  - 별칭 검색과 `스킬·역할` 열이 있지만 alias·role 필드가 없습니다.
  - L115는 상충 근거 유지를 요구하지만 속성에는 `value`와 `evidence_ref`가 하나씩입니다.
  - 표의 `installations[]`와 예시의 `installations.value[]`가 다릅니다.
  - "서버 발급 항목 ID"(L88)와 `skill_id`(L126)의 관계가 불명확합니다.
  - `마지막 확인`이 `fetched_at`으로 구현되면 오래된 근거가 최신처럼 보입니다.
- **최소 수정:** 이력·페이지 구조, alias·role, `candidates[]`를 추가합니다. ID를 통일하고 `마지막 확인`이 어느 시각인지 정합니다. 페이지 일부만 받은 상태의 검색·집계 규칙도 둡니다.
- **시험·담당:** SM-06·11·12·16, GPT·Viewer 담당. **G0 의존:** 원천 지원 여부만 의존합니다.

### M-3. schema·identity·완전성의 fail-closed 규칙 부족
- **위치:** DESIGN L54, L87, L112, L121–128, L146, L235
- **반례**
  - `schema_version`이 없어 SM-24의 "미지 schema" 보류를 판별할 기준이 없습니다.
  - 완전성이 `section`별뿐이라 두 호스트 중 하나가 실패할 때 호스트별 부재를 판정하기 어렵습니다.
  - 권한 호스트가 0개이면 공허하게 COMPLETE가 되어 `EMPTY_VERIFIED`("설치 0건")가 될 수 있습니다.
  - scope 밖 `host_alias` 행이나 중복 identity가 왔을 때의 거부 규칙이 없습니다.
  - 허용 목록이 "…등"으로 열려 있어 SM-09의 "제한 필드 0건"을 판정할 수 없습니다.
- **최소 수정**
  - `schema_version`을 추가하고 미지 버전은 전체 거부합니다.
  - 완전성은 (host, section) 단위로 둡니다.
  - 권한 범위가 비면 `EMPTY_VERIFIED`를 금지합니다.
  - 범위 밖 행이 있으면 응답 전체를 거부합니다.
  - 필드 allowlist를 열거하고 목록 밖 필드는 서버에서 제거, 어댑터에서 거부합니다.
  - 비권한 호스트는 DENIED 행도 만들지 않습니다.
- **시험·담당:** SM-04·05·09·24, GPT·서버 담당·Viewer 담당. **G0 의존:** 부분 의존.

### M-4. 활성 revision과 digest의 비교 대상이 정의되지 않음
- **위치:** DESIGN L18, L30, L33, L89, L91, L116, L142
- **반례**
  - Loader, 서비스, Runner가 정상적으로 서로 다른 revision을 쓰는데 `active_version`이 하나라서, 거짓 CONFLICT가 나거나 임의 선택됩니다.
  - 공개 ZIP의 SHA-256과 설치 트리 digest를 비교하면 거짓 `DIGEST_CONFLICT`가 납니다.
  - Skill Updater의 과거 설치 영수증만으로 `PRESENT`를 표시하면, 제거된 스킬이 설치됨으로 남습니다.
- **최소 수정:** 활성 관측에 소비 주체(role)를 두고, digest에 대상 종류와 알고리즘을 두어 같은 종류만 비교합니다. `PRESENT`가 가능한 `source_kind`를 제한하고 영수증만 있으면 "과거 설치 근거"로 표시합니다.
- **시험·담당:** SM-03·13·19·20, GPT·Skill Updater 담당. **G0 의존:** G0-05.

### M-5. 실행 상태와 필터의 매핑이 없음
- **위치:** DESIGN L74, L112, L146, READY L78
- **반례**
  - `실패·차단` 필터가 있지만 실행 enum에 BLOCKED가 없습니다. "차단"이 권한 거절인지 실행 차단인지 알 수 없습니다.
  - QUEUED, CANCELLED, TIMEOUT 같은 원천 상태가 있다면 매핑 규칙이 없어 UNKNOWN으로 묻힐 수 있습니다.
  - `NOT_RUN`이 속성 상태와 `execution_status` 양쪽에 있어 "시도 없음"과 "등록 후 미실행"이 섞입니다.
- **최소 수정:** 원천 상태 매핑표, `확인 필요`와 `실패·차단`의 포함 조건, 두 `NOT_RUN`의 구분을 정의합니다. `NOT_RUN` 확정에는 실행 원천의 완전성과 보존 기간 근거를 요구합니다.
- **시험·담당:** SM-07·22에 필터 소속 검사를 추가, GPT·Job-list 담당. **G0 의존:** 원천 enum은 G0-06.

### M-6. 합성 개발의 gate와 F 단계 기준이 없음
- **위치:** DESIGN L57, L219, L226–227, L232, L237, READY L94, L97, L113
- **반례**
  - SM-01·08·15·16·26은 `I`, SM-21은 `I/H`뿐인데 READY는 이들을 합성 fixture 그룹에 배치합니다. `I`는 기준선이 필요하므로 G0 전에는 권한 경합 로직의 합격 기준이 없습니다.
  - "feature gate OFF"는 위치, 기본값, 전환 권한이 정의되어 있지 않습니다. 브라우저 플래그만이면 임의로 켤 수 있습니다.
  - 실조회 실패 시 `demo-data.js`로 대체되면 합성 SUCCESS가 운영값으로 보일 수 있습니다.
- **최소 수정**
  - 해당 SM에 `F` 단계를 추가합니다. I/H 결과와는 분리합니다.
  - gate는 빌드 또는 서버 측에 두고 기본값 OFF, 설정 불명 시 OFF로 합니다.
  - fixture 대체(fallback)를 금지하고 합성 표시를 화면에 상시 노출합니다.
- **시험·담당:** SM-26에 "gate 설정 누락·조작 시 실호출 0건", "조회 실패 시 fixture 표시 0건"을 추가, Viewer 담당. **G0 의존:** 아니오.

### M-7. 수락시험의 합격 판정 방법이 부족
- **위치:** DESIGN §8(L208–237), READY L101
- **반례**
  - SM-18의 "비읽기 HTTP 0건"을 HTTP verb로 판정하면, POST 기반 읽기(MCP를 쓰는 경우 등)는 거짓 FAIL이 되고 부작용 있는 GET은 통과합니다.
  - 브라우저 spy로는 서버가 내부에서 실행하는 Job, MCP, LLM 호출을 볼 수 없습니다.
  - 기존 화면의 배경 호출과 신규 모듈의 호출을 구분하지 않습니다.
  - SM-09 H가 NOT_RUN일 때 실데이터를 켤 수 있는지 정한 필수 시험 집합이 없습니다.
  - SM-08의 100회는 전환 유형과 지연 주입 순서가 없어, 100회 모두 같은 순서여도 통과합니다.
- **최소 수정**
  - 읽기 method allowlist와 서버 측 호출·상태 전후 관측으로 판정합니다.
  - 기준선 호출과의 차이를 비교합니다.
  - 단계별 필수 PASS 목록을 두고, 필수 항목의 SKIP·NOT_RUN은 차단합니다. 보안 항목 후보는 SM-02·08·09·18·21·26입니다.
  - 100회는 전환 유형별 응답 순서를 지정합니다.
- **시험·담당:** 위 SM의 절차 보정, GPT·Viewer 담당. **G0 의존:** H 항목은 의존.

### M-8. G0 인계의 전달 경로가 현실적이지 않음
- **위치:** GUIDE L14, G0REQ L4–5, READY L19·L23·L117, DESIGN L167
- **반례**
  - GUIDE에 따르면 업무 GPT는 L1Work handoffs 읽기와 프롬프트 작성만 하고, 실행은 사용자의 수동 전달 후 로컬 Agent가 합니다. 반면 READY L117은 "업무 GPT/로컬 Agent가 수행"한다고 적었습니다.
  - G0REQ는 "첨부 원문" r0002를 참조하는데, READY에 따르면 원격 게시본은 없습니다.
  - 결과 반환처가 Work ID로만 적혀 있어, PUBLIC이라고 기록된 CoWork 경로와 업무 Workspace가 혼동될 수 있습니다.
- **최소 수정**
  - G0REQ를 자기완결형으로 만들고 B-3 판정표를 포함합니다.
  - `GPT 작성 → 사용자 수동 전달 → 로컬 Agent 실행 → 비식별 확인 → 사용자 반환` 순서와 각 담당을 적습니다.
  - 원본 보존 위치와 반환 위치를 구분하고, PUBLIC 게시는 별도 승인으로 명시합니다.
- **시험·담당:** 설계 문맥이 없는 수행자가 G0REQ만으로 회신 표를 채울 수 있는지 검토, GPT. **G0 의존:** G0 착수 전.

---

## MINOR (개선 제안)

| ID | 위치 | 반례·근거 | 최소 수정 | 담당 / 시험 / G0 |
|---|---|---|---|---|
| m-1 | READY L105–108, DESIGN L204 | 충돌 파일이 3개뿐이라 `demo-data.js`, `VERSION`, `manifest.sha256`, preview, build 도구, README의 병렬 충돌이 빠짐. 패키지 전체 복원은 다른 stream의 변경도 되돌릴 수 있음 | 충돌 목록 확대. G0-01 전에는 신규 파일만 작업. 적용 전에 복원 패키지 SHA 확보 | Viewer 담당 / SM-19·24 / 예 |
| m-2 | DESIGN L63–69 | 보안 파기와 미저장 guard의 우선순위가 없음. "머무르기"가 파기를 막거나, 전체 비움이 Work 초안을 지울 수 있음 | 파기는 guard와 무관하게 스킬 관리 namespace에만 적용하고 초안은 보존 | Viewer 담당 / SM-17·21 / 부분 |
| m-3 | DESIGN L227, L230 | SM-16은 측정을 해도 NOT_RUN이 됨. 전체 재조회 0건은 임계 없이 판정 가능. 화면당 요청 수와 서버 합성 부하 상한이 없음. SM-19는 digest와 롤백이 한 ID | 하위 판정 분리, "측정됨·미판정" 기록, 요청 수 상한 추가 | GPT / SM-16·19 / 임계만 |
| m-4 | DESIGN L56, L93, L225 | 외부 직접 링크는 SM-14의 권한 재검증 지점이 불명확. 불투명 참조를 해석하는 호출은 추가 읽기 경로 | 링크 allowlist 소유자와 해석 호출을 G0 항목에 추가 | 서버 담당 / SM-10·14 / 예 |
| m-5 | DESIGN L186, READY L54 | B안 확장에서 신규 Collector, DB, 서버 캐시, 실행 우회를 금지하는 문장이 없음 | 금지 조항을 명시 | GPT / SM-18 / 아니오 |
| m-6 | READY L9, L16–20, L105 | "신규 리뷰 요청 없음" 상태가 이번 REQUEST와 맞지 않음. 근거 링크 상당수가 가변 `main`이라 SM-25의 commit 고정 기준과 차이 | 상태 문구 갱신, commit 고정 | GPT / SM-25 / 아니오 |

---

## 직접 읽은 것과 패키지의 주장

- **직접 읽음:** 패키지 4개 파일 전문. `FILE_INDEX.txt`의 크기는 REQUEST에 적힌 세 문서의 크기와 일치합니다.
- **패키지의 주장(확인하지 않음):** R1 REVISE 결과와 영수증 `ok=true`, 각 원격 문서의 SHA-256, r0002 원격 404, 저장소 PUBLIC 상태, v0.5.8 ZIP의 해시와 51개 항목, 기존 Node 테스트 6건과 신규 2건, "R0002_DESIGN_RESPONSE=CHECKED".
- 이번 리뷰에서 실행한 시험은 없으며, SM-01~26은 모두 **NOT_RUN**입니다.

## 다음 한 행동

**GPT가 보정본 한 묶음을 작성합니다.** B-1 결속 진리표와 B-2 인증 범위 계약을 설계에 반영하고, B-3 판정표를 포함한 자기완결형 G0REQ 개정본을 만듭니다. G0 수행은 그 개정본을 승인된 경로로 전달한 뒤가 적절합니다.

---

## 읽은 지식 파일
- 고정(pinned) 지식 파일: **없음**(REQUEST에 지정 없음)
- 참고 컨텍스트: `__SKILL_COLLAB_CONTEXT__/FILE_INDEX.txt`

## 판단 기준 consumer profile
| Profile | 판단 |
|---|---|
| l1-workspace-viewer | 메뉴·route·guard 분리 방향은 타당. B-2, M-2, M-6 보정 필요. 코드 수준 적합성은 미확인 |
| skill-updater | 설치·롤백 소유권 침범은 문서상 없음. 설치 영수증과 현재 설치의 구분 필요(M-4) |
| job-list | 실행 판정 소유권은 유지됨. 시도 식별과 상태 매핑 보정 필요(B-1, M-5) |
| work-ledger-kernel | 후속 범위로 분리되고 쓰기 0건(SM-18) 기준이 있음. 서버 측 관측 방법 필요(M-7) |

## 미확인 범위
- Linux G0-01~07 전부
- 활성 Viewer 빌드, 실제 읽기 경로, 서버 ACL, 응답 원문, 캐시 동작
- v0.5.8 ZIP의 코드, menu/router/adapter/write guard의 함수 수준 구조(입력에 코드 없음)
- Job-list/Runner의 재시도·run_id 의미, 상태 enum, Loader의 활성 판정 방식
- 사내 LLM(Qwen)·MCP·Skill Updater·Kernel의 동작
- 외부 링크의 내용과 해시, 개별 패키지 파일의 SHA-256(재계산하지 않음)
- Windows 정적 읽기는 Linux 동작을 검증하지 않음

## 공통 지식 보정 제안 (적용 여부는 GPT 결정)
1. 운영 상태 조회 계약의 공통 필수 항목으로 `schema_version`, 서버 발급 인증 범위 식별자, (host, section) 단위 완전성을 둡니다.
2. 실행 결과 표시는 원천 실행 상태, 증거 결속, 활성본 일치를 별도 축으로 다루고, 증거가 없다는 이유로 실패를 숨기지 않습니다.
3. G0 판정은 "필수 증거에 UNKNOWN·NOT_RUN이 있으면 HOLD"를 기본으로 하고, 인계 요청서에 판정표를 직접 포함합니다.
4. "비읽기 호출 0건"은 HTTP verb가 아니라 method allowlist와 서버 측 부작용 관측으로 판정합니다.
