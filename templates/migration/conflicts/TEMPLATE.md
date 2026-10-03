<!--
사용법
1. 이 파일을 복사하여 migration/conflicts/CONF-NNN-short-slug.md 로 저장한다. NNN 은 3자리 순번 (001부터).
2. 이 주석 블록은 삭제한다.
3. memory-curator 는 충돌 사실과 근거만 기록한다. 어느 쪽이 맞는지 판단하지 않는다.
4. Resolution 은 Main Agent (또는 사용자) 만 작성한다. 해결되면 Status 를 resolved 로 바꾸고,
   결정이 중요하면 memory/decisions/ 에 DEC record 를 만들어 연결한다.
5. 해결된 conflict 파일은 삭제하지 않는다. 왜 그렇게 정리했는지의 근거가 된다.
-->

# CONF-NNN: <충돌 제목>

- Date: YYYY-MM-DD
- Status: open <!-- open | resolved | dismissed -->
- Sources: <관련 legacy source-id, 현재 프로젝트 파일 등 충돌 당사자>
- Related: <MANIFEST 경로, 다른 CONF, DEC>

## Conflict

<무엇과 무엇이 어떻게 다른가. 사실만 기록한다.>

## Evidence

- <side A>: <원본 경로, 인용, 날짜>
- <side B>: <원본 경로, 인용, 날짜>

## Impact

<이 충돌이 해결되지 않으면 무엇이 막히는가. 어떤 승격 후보가 이 판단에 의존하는가.>

## Resolution

<!-- Main Agent / user 만 작성 -->
- Decided by:
- Date:
- Decision: <채택한 쪽과 이유. 중요하면 DEC-NNN 으로 기록하고 링크>
