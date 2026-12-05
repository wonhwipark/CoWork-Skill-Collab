---
schema: SKILL_COLLAB_REVIEW_RESULT_V1
review_id: "REQ-L1-WORKSPACE-VIEWER-V050-DESIGN-R1-20261122|1|a133d8703cc36a7f74cce8de1fd37db757052ed6a44030bc05fea89a05c253fa|1"
responds_to_request_id: "REQ-L1-WORKSPACE-VIEWER-V050-DESIGN-R1-20261122"
responds_to_request_revision: "1"
package_sha256: "a133d8703cc36a7f74cce8de1fd37db757052ed6a44030bc05fea89a05c253fa"
skill_id: "l1-workspace-viewer-wiki-integrated"
run_policy_ref: "POLICY-STATIC-V1"
knowledge_refs: []
consumer_profiles: ["viewer-v050-today-assistant-independent-design-review"]
reviewer_os: WINDOWS
review_scope: CODE_REVIEW
test_policy: "STATIC_ONLY"
execution_status: COMPLETED
limitations: ["static review by an automatically started Claude Code process; no package code was executed", "knowledge files were delivered as the REQUEST pinned them; which parts were actually read is reported by the reviewer in the text", "reviewer host is Windows; Linux, in-house LLM and MCP behaviour are not verified by this review"]
---

# 리뷰 결과

# Viewer v0.5.0 오늘의 업무·우측 업무 도우미 독립 디자인 리뷰 (R1)

request_id: REQ-L1-WORKSPACE-VIEWER-V050-DESIGN-R1-20261122 / package_sha256: a133d870…253fa

## 총평: ACCEPT_WITH_CHANGE

BLOCKING 결함은 찾지 못했습니다. 아래 MAJOR 4건은 현장 시험 전에 고치길 권합니다. 업무 호스트 연결 전에는 대부분 드러나지 않고, 연결한 뒤에 사용자에게 보이는 부분입니다.

**검증 구분**
- `STATIC_DESIGN_REVIEW`: 수행했습니다. 아래 파일을 직접 읽었습니다.
  - `assistant.js`, `assistant-client.js`, `assistant.css`, `viewer-integrated.css`
  - `index.html`, `INTEGRATION_ASSISTANT.md`
  - 자체시험 결과 2건
  - `app.js`의 라우팅·패널·키 처리 일부
- `VISUAL_INSPECTION`: NOT_RUN. 화면을 보지 않았습니다.
- `BROWSER_EXECUTION`: NOT_RUN. 아래 반응형·포커스·줌 판단은 CSS·JS를 읽고 추정한 것입니다.
- `BUSINESS_HOST_VALIDATION`: NOT_RUN. Linux, 실제 호스트 어댑터, LLM, 권한, 요청 복구는 확인하지 못했습니다.

## MAJOR

### M1. Work별 대화 키에 날짜가 들어 있어 자정이 지나면 대화가 끊김
- 위치: `assets/assistant-client.js` 의 `key()`, `assets/assistant.js` 의 `select()`(`context={...raw,date:api.kstDay()}`).
- 증거: 키가 `[date, 'work:'+workId]`입니다. 요청 문서는 "같은 Work의 대화·초안이 이어짐"이라고 설명하지만, 키는 날짜별로 갈립니다.
- 반례: 야간에 진행 중이거나 `uncertain`인 요청이 있는 Work를 다음 날 열면 새 세션이 열립니다. 이전 `lastId`, `proposal`, 초안이 보이지 않아 `getRequest`로 복구할 경로가 사라집니다. 이 상태는 "자동 재전송 없는 복구" 안내와 어긋납니다.
- 최소 수정: 대화 키는 Work/문서 기준으로 하고, `date`는 오늘 목록 조회와 요청 scope에만 씁니다. 날짜가 바뀌면 안내 문구를 보여 줍니다.
- 확인: A04의 KST 자정 시험에서 같은 Work의 대화·`lastId` 유지 여부를 봅니다. `tests/assistant-client.cjs`의 "KST date boundary"가 키 분리를 기대한다면 그 기대를 함께 바꿔야 합니다.

### M2. 오늘 목록의 상태 표시가 "미확인·실패·완료 근거"를 구분하지 못함
- 위치: `assistant.js` 의 `loadToday()`, `labels`.
- 증거 (4건):
  1. 알 수 없는 상태는 `NEEDS_INPUT`으로 바뀌어 "확인·대기" 건수에 들어갑니다. "상태 미확인"이라는 문구가 코드에 있어도 도달하지 않습니다.
  2. 요약은 진행·확인/대기·완료 3개만 셉니다. `BLOCKED`, `FAILED`, `RECEIVED`, `UNCERTAIN` 카드는 목록에는 나오지만 요약에서 빠져 카드 수와 합이 맞지 않습니다.
  3. 카드의 `COMPLETED`가 "완료 · 영수증 확인"으로 표시되는데, 목록 응답에는 `receiptId`가 없고 검증도 하지 않습니다. 완료 표시가 근거보다 앞섭니다. 대화 쪽 `result()`는 영수증이 없으면 거부하므로 두 경로가 일관되지 않습니다.
  4. `TODAY_NOT_CONNECTED`, `HOST_NOT_VERIFIED`, `INVALID_RESPONSE`, 네트워크 오류가 모두 같은 문구로 나옵니다. `workId`나 `title`이 없는 항목은 조용히 버려지고, 200건을 넘으면 알림 없이 잘립니다.
- 반례: 서버가 `ARCHIVED` 같은 새 상태를 보내면 "확인 필요"로 보입니다. 서버에 목록 API가 없는 경우와 권한이 거부된 경우도 같은 화면입니다.
- 최소 수정:
  - 알 수 없는 상태는 별도 "상태 미확인"으로 표시합니다.
  - 요약에 "기타/보류/실패" 칸을 추가합니다.
  - 목록 카드의 완료는 "완료(영수증은 대화에서 확인)"로 낮추거나 `receiptId`가 있을 때만 영수증 표시를 붙입니다.
  - 오류를 미연결/권한/응답 형식/네트워크로 나눕니다.
  - 생략·잘림 건수를 표시합니다.
  - 조회 시각을 표시합니다.
- 확인: 상태가 각각 다른 모의 응답 6~7종과 `items:[]`, 거부, 형식 오류 응답으로 합계와 문구를 확인합니다. 이 시험은 브라우저에서 해야 합니다.

### M3. 확정 실패도 `UNCERTAIN`으로 처리되어 막다른 상태가 생김
- 위치: `assistant-client.js` 의 `Session.send` 내부 `catch(e){this.uncertain=true; throw RESPONSE_UNCERTAIN}`, `Session.refresh`.
- 증거: `host.send`가 거부(권한·검증 오류)로 끝나도 같은 `catch`로 들어가 `uncertain=true`가 됩니다. 이후 전송이 막히고 `STATUS_NOT_AVAILABLE`을 받습니다. 호스트에 `getRequest`가 없거나 서버가 요청 번호를 몰라도 마찬가지입니다. 새로고침 외에는 풀 방법이 없고, 새로고침하면 `lastId`도 사라집니다.
- 반례: 어댑터가 403이나 `BLOCKED` 계열 오류를 던지면 "처리 여부 확인 필요"에서 빠져나올 수 없습니다.
- 최소 수정:
  - 어댑터 계약에 "전달 전 확정 거부(`definite:true`)"와 "응답 불명"을 구분하는 오류 형태를 추가합니다.
  - 확정 거부는 `uncertain`을 켜지 않습니다.
  - `STATUS_NOT_AVAILABLE`일 때는 "요청 번호를 업무 담당자에게 전달" 안내와 함께 복사 가능한 요청 번호를 보여 줍니다.
- 확인: A07에서 `send`가 거부될 때와 응답이 끊길 때를 따로 시험합니다.

### M4. 키보드 포커스: 탭 전환 시 포커스 유실, 트랩 목록 불완전
- 위치: `assistant.js` 의 `tab()`과 탭 `keydown`, `app.js` 48행의 Tab 트랩.
- 증거:
  - 1041~1300px(또는 MSC 모드)의 드로어에서 ←/Home으로 "목차"를 선택하면 `l1viewer:close-assistant`가 `closePanels(false)`를 호출해 드로어를 닫습니다. 직후 `$('outline-tab').focus()`는 닫힌(숨겨진) 패널 안의 요소를 가리킵니다. 포커스가 `body`로 떨어지고 트리거로 복원되지 않습니다.
  - 트랩의 focusable 목록(`button,a[href],input,[tabindex="0"]`)에 `textarea`와 `:disabled` 제외 조건이 없습니다. 전송 중에는 마지막 요소인 "보내기" 버튼이 `disabled`입니다. 이 버튼을 `last`로 잡으면 `last.focus()`가 먹지 않습니다. Tab으로 패널 밖으로 나갈 수 있고, Shift+Tab 순환도 어긋납니다.
  - Escape는 입력창에서도 패널을 닫습니다. IME 조합 중 Escape에 대한 `isComposing` 처리가 없습니다. 초안은 Map에 남지만 조합 중인 입력이 의도치 않게 닫힙니다.
- 최소 수정: 탭 전환 때 드로어를 닫지 말고 보이는 패널로 포커스를 옮기거나, 닫는다면 `lastTrigger`로 복원합니다. 트랩 선택자는 `:not([disabled])`를 쓰고 `textarea`를 포함합니다. Escape 처리에 `!e.isComposing`을 추가합니다.
- 확인: 1200px에서 키보드만으로 열기 → ← → Tab 순환 → Esc 순서로 포커스 위치를 확인합니다. A03에 이 항목을 추가합니다.

### 조건부 확인 요청 (자료 부족, 결함으로 확정하지 않음)
넓은 화면에서 도우미를 열면 본문 폭이 얼마나 남는지 확인이 필요합니다. 1301px 근처에서 좌측 너비를 최대 520px(`aria-valuemax=520`)로 넓히고 도우미 380px를 열면 본문 열이 약 320px 안팎(1301−520−380−여백)이 됩니다. `preferences.js`의 "responsive width bounds"가 `assistant-open`의 380px 우측 열을 반영하는지는 읽지 않았습니다. 시험 결과 파일의 PASS 항목은 이 조합을 다루지 않습니다.

## MINOR
- **다크 테마 대비**: `assistant.css`의 선택된 탭 색 `#1e40af`는 다크 테마 override가 없습니다. 다크 배경 `#0f172a` 위에서 대비가 약 2:1로 추정되어 AA에 못 미칠 수 있습니다. `.assistant-send`는 흰 글자라 문제없습니다. 실제 대비는 NOT_RUN입니다.
- **200% 줌·낮은 뷰포트**: `.assistant-shell`은 고정 `height`이고 `min-height:280px`입니다. 헤더·모드·범위·빠른 버튼·입력창이 줄지 않으므로, 높이가 낮을 때 `log`가 최소 100px로 줄고 나머지가 넘칠 수 있습니다. 확인이 필요합니다.
- **320px 상단바**: 760px 이하에서 `flex-wrap:nowrap`인데 탐색, 로고, 검색, 합성 데모, 도우미, 설정, 아바타가 들어갑니다. 320px에서 가로 넘침이 예상됩니다(A01에서 확인).
- **글로벌 범위 제안 버튼**: workId·revision이 없는 제안의 실행 버튼이 활성 상태이고, 클릭하면 오류 문구가 나옵니다. 처음부터 비활성으로 두고 사유를 표시하면 좋습니다.
- **상태줄 덮어쓰기**: `render()`가 `status.textContent`를 매번 덮어써서, 탭 전환이나 재렌더링에서 오류 문구가 사라집니다. 또 `role=log aria-live` 영역과 `role=status`가 같은 내용을 두 번 읽어 줄 수 있습니다.
- **터치 대상 크기**: 빠른 버튼 32px, `.assistant-tool` 34px, `.today-actions a` 약 32px입니다. WCAG 2.2 AA 최소(24px)는 충족하지만, 모바일에서 44px 권장에는 못 미칩니다.
- **데모 문구**: "요청 내용을 준비했어요"는 합성 답변이라는 라벨 안에 있지만, 실제로 준비된 것이 없으므로 "예시 문구예요"로 바꾸는 편이 안전합니다.
- **조회 시각 부재**: 오늘 목록에 조회 시각이 없습니다. `INTEGRATION_ASSISTANT.md`가 "갱신 시각"을 현장 확인 항목으로 넘겨 두었으니 UI에도 자리를 마련하면 좋습니다.

## 유지할 강점
- 합성/실제 구분: 모드 배너, 오늘 화면의 "예시 ·" 접두어, "합성 예시" 라벨, `connect-src 'none'`을 일관되게 씁니다.
- 실행 안전 장치:
  - 제안 시점의 Work/revision을 고정합니다.
  - 명시적 실행 버튼이 있고, 전송 중에는 중복 전송을 막습니다.
  - 자동 재전송이 없고, `COMPLETED`는 영수증 없이 받지 않습니다.
- 역할 경계: `assistant-client.js` 상단 주석과 `INTEGRATION_ASSISTANT.md`가 "설치 API 사실이 아님"을 분명히 적습니다. 새 서버나 DB를 요구하지 않습니다.
- 접근성 기본기: 탭리스트 roving tabindex와 방향키, `textContent` 렌더링, 링크 `docId` 인코딩, Ctrl/⌘+Enter와 `isComposing` 처리, `prefers-color-scheme` 대응.
- 기존 UI와의 공존: 오늘 화면에서 `#meta-toggle`만 숨깁니다. 탐색·필터·MSC 모드와 `assistant-open` 규칙이 분리되어 있습니다.

## 우선 수정 3개
1. M2: 상태 구분(미확인/기타 카운트/완료 근거)과 조회 실패 사유 분리.
2. M1 + M3: 대화 키에서 날짜 제거, 확정 거부와 응답 불명 구분, 복구 막다른 길 해소.
3. M4: 탭 전환 포커스 복원, 트랩 선택자 보강, Escape+IME.

## 업무 GPT 인계 보완
- 어댑터 계약(`INTEGRATION_ASSISTANT.md` §3)에 "확정 거부 vs 응답 불명" 구분과 `listToday` 항목의 `receiptId`(선택)·조회 시각 필드를 추가합니다.
- 현장 시험표에 다음을 추가합니다. A01에 "본문 열 폭: 좌측 520px 상태 + 도우미 열림", A03에 "드로어에서 탭 전환 후 포커스 위치", A04에 "자정 이후 같은 Work 대화 유지".
- 완료로 보고하지 마세요. 이 리뷰는 정적 디자인 리뷰일 뿐, 사용자 시험·실제 서버·접근성 PASS가 아닙니다.

## 기존 Work의 다음 한 행동
M1~M4를 수정한 v0.5.1을 만든 뒤, 업무 환경에서 A01·A03·A04·A07을 먼저 실행해 결과를 PASS/FAIL/NOT_RUN으로 기록합니다.

## 실제로 읽은 지식 파일
핀된 지식 파일은 없었습니다(none pinned). 읽은 파일은 `__SKILL_COLLAB_CONTEXT__/FILE_INDEX.txt`와 위에 적은 패키지 파일뿐입니다.

## 판단 기준으로 삼은 consumer profile
`viewer-v050-today-assistant-independent-design-review`

## 확인하지 못한 것
- **직접 읽지 않은 파일**: `standalone-preview.html`(index와 같은 source라는 주장만 확인), `preferences.js`, `navigation.js` 전체, `style.css`/`professional-theme.css` 전체, `tests/*.cjs`와 `browser_check.py`, `source-pin.json`, `manifest.sha256`. 해시·ZIP 일치는 검증하지 않았습니다.
- **자체시험 25 PASS**(10+15): 파일 목록·키 격리·클라이언트 상태 로직 정도를 보여 주는 결과이고, 직접 실행한 PASS는 아닙니다. 오늘 화면·포커스·레이아웃·접근성 시험은 목록에 없습니다.
- **실행하지 못한 항목**: 브라우저 실행, 시각 확인, 1440/1300/1040/760/390/320px 실측, 줌 200%, 실제 `L1ViewerAssistantHostAdapter` 동작, 서버 측 중복 방지·영수증·ACL/CSRF, Linux·LLM·MCP 동작.

## 공통 지식에 대한 수정 제안 (적용 여부는 GPT 결정)
- 어댑터 계약 문서에는 "응답 불명(UNCERTAIN)"과 "전달 전 확정 거부"를 별도 오류 분류로 명시하는 것을 제안합니다.
- UI 리뷰 체크리스트에는 두 항목을 넣을 것을 제안합니다. 하나는 "상태 요약 건수 = 카드 수 + 미분류"이고, 다른 하나는 "목록 화면에서 영수증 근거 없이 '완료' 표기 금지"입니다.
- 시험 정책에는 "브라우저 시험이 없는 UI 자체시험 PASS는 화면 PASS로 승격하지 않는다"는 문구를 제안합니다.
