# memory/knowledge

프로젝트를 진행하면서 얻은, 장기적으로 재사용할 가치가 있는 지식을 저장한다.

## What to Store

- 외부 문서 (datasheet, reference manual, API·tool 문서) 에서 확인한 중요한 내용
- 특정 component / interface / protocol 에 대한 정리
- debugging 과정에서 발견한 중요한 원인과 사실
- 반복적으로 사용할 기술적 지식 (빌드 절차, tool 사용 시 주의점 등)
- 향후 다시 참고할 분석 결과
- 주제별 작업 규칙과 함정 — 그 주제의 문서 안에 둔다 (STATE·HANDOFF 에 두지 않는다)

## What Not to Store

- 일회성 작업 로그, 대화 내용 그대로
- 코드를 읽으면 바로 알 수 있는 내용 (구현이 source of truth)
- 의사결정 기록 → `memory/decisions/`
- 현재 진행 상태 → `memory/STATE.yaml`, `memory/HANDOFF.md`

## File Rules

- 파일명은 주제 기반, 영어 소문자와 하이픈. 예: `build-environment.md`, `payment-api-limits.md`, `flaky-upload-root-cause.md`
- 하나의 파일은 하나의 주제를 다룬다. 주제가 커지면 분리한다.
- 같은 주제의 문서가 이미 있으면 새로 만들지 않고 갱신한다.
- 새 문서를 만들면 아래 "Index" 에 한 줄을 더한다.

## Document Format

각 문서 상단에 메타 정보를 둔다.

```text
- Last verified: YYYY-MM-DD
- Status: verified | unverified | outdated
- Source: <외부 문서 이름/링크, 관련 코드 경로, 사용자 진술 (날짜), 또는 "debugging 과정에서 확인">
```

- 확인되지 않은 내용은 본문에 `unverified` 로 표시한다.
- 구현과 다른 내용을 발견하면 문서를 갱신하거나 Status 를 `outdated` 로 바꾼다.

## Index

| 파일 | 주제 |
|---|---|

## Search

이 목록과 파일명, grep 으로 찾는다. 문서가 많아져 찾기 어려워지면 그때 semantic search 도입을 검토한다.
