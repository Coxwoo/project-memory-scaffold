<!--
사용법
1. 이 파일을 복사하여 memory/decisions/DEC-NNN-short-slug.md 로 저장한다.
   NNN 은 3자리 순번 (001부터), slug 는 영어 소문자와 하이픈. 예: DEC-001-use-sqlite-for-local-cache.md
2. 이 주석 블록은 삭제한다.
3. 모든 선택을 기록하지 않는다. 나중에 "왜 이렇게 설계했지?" 라는 질문이 나올 만한 결정만 남긴다.
4. 결정이 뒤집히면 새 record 를 만들고, 이전 record 의 Status 를 "superseded by DEC-NNN" 으로 바꾼다. 이전 record 는 삭제하지 않는다.
5. 결정은 그대로이고 새 사실·확인·세부만 더해지면 새 record 를 만들지 않는다. 새 내용은 쪽지로 저장되고 (memory/saved/), deep save 때 이 문서의 해당 절에 합친다. 뒤에 덧붙이기만 하지 않는다.
   합친 뒤에는 맨 위에 "## Current Conclusion" (다섯 줄 안팎) 과 절 목록을 두고, 뒤집힌 값은 "## Change History" 에 한 줄로 남긴다 (언제, 무엇에서 무엇으로, 왜).
6. 이유가 전달되지 않았으면 지어내지 않는다. "not provided — Main Agent 확인 필요" 로 남긴다.
7. 사용자가 정한 결정은 사용자 원문을 바꾸지 않고 인용한다. 확신의 정도와 범위가 말에 담겨 있다.
-->

# DEC-NNN: <결정 제목>

- Date: YYYY-MM-DD
- Status: accepted <!-- proposed | accepted | superseded by DEC-NNN | deprecated -->
- Decided by: <main-agent | user | main-agent + user>
- Related: <관련 파일 경로, 다른 DEC, knowledge 문서>

## Context

<어떤 상황에서 이 결정이 필요했는가. 요구사항, 제약 조건, 당시 알고 있던 사실.>

## Decision

<무엇을 하기로 했는가. 구체적으로.>

## Reason

<왜 이 선택인가.>

## Alternatives Considered

- <대안 A>: <채택하지 않은 이유>
- <대안 B>: <채택하지 않은 이유>

## Consequences

<이 결정으로 생기는 영향과 제약, 후속 작업, 되돌리려면 무엇이 필요한가.>
