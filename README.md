# ta-kit · 기술영향평가

**Claude Code와 Codex에서 기술영향평가를 진행하는 플러그인입니다.** 기술이 도입되면 어떤 집단이 편익과 부담을 나눠 갖는지 살피고, 현행 방식을 유지할 때와 정책을 바꿀 때의 차이를 비교합니다.

의뢰서로 평가 질문을 정하고, 분석 근거와 외부 검토 의견을 보고서까지 추적합니다. 실제 면담·회의 운영과 의사결정은 담당자가 맡습니다. 자료가 부족하면 한계와 후속 조사 항목을 남깁니다.

[설치](#설치) · [시작하기](#시작하기) · [의견 수렴](#의견-수렴) · [인계 전 점검](#인계-전-점검)

## 설치

### Codex

[플러그인 마켓플레이스](https://developers.openai.com/codex/plugins/build/)를 지원하는 Codex CLI에서 실행합니다.

```bash
codex plugin marketplace add parkjui92/ta-kit
codex plugin add ta-kit@ta-kit
codex plugin list --marketplace ta-kit
```

이미 등록했다면 첫 명령 대신 `codex plugin marketplace upgrade ta-kit`을 사용합니다. 설치 후 새 대화에서 `$ta-orchestrator`로 시작합니다. Codex에서는 스킬이 역할별 지침을 읽습니다. 독립적으로 검수할 수 없는 환경에서는 검토자에게 넘길 자료를 정리하고 검수 대기로 표시합니다.

### Claude Code

```bash
claude plugin marketplace add parkjui92/ta-kit
claude plugin install ta-kit@ta-kit
```

새 세션에서 `/ta-kit:ta-orchestrator`를 실행하거나 기술영향평가를 요청하세요. 갱신할 때는 `claude plugin marketplace update ta-kit` 후 `claude plugin update ta-kit@ta-kit`을 실행합니다. 출처 충돌 오류가 나면 기존 마켓플레이스의 경로와 저장소를 먼저 확인하세요.

## 시작하기

의뢰서와 기초 자료를 작업 폴더에 두고 아래처럼 요청합니다.

> 공공도서관의 자동 통역 도입을 평가하려고 해. 의뢰서를 읽고 현재 통역 서비스와 비교할 기준을 정리해 줘. 이용자·사서·통역사별 편익과 부담을 조사할 질문과 필요한 자료를 제안해 줘.

이후 기존 자료와 비식별 회의록을 추가해 작업을 이어 갑니다.

> 제공한 검토 의견을 쟁점별로 나누고, 기존 분석과 충돌하는 의견을 표시해 줘. 정책 대안마다 비용을 누가 부담하는지, 어떤 조건에서 결과가 달라지는지 비교해 줘.

| 단계 | 주요 산출물 | 스킬 |
|---|---|---|
| 평가 설계 | 기술 정의, 기준선, 평가 질문과 조사 방법 | [ta-scope](skills/ta-scope/SKILL.md) |
| 영향 분석 | 집단별 영향 행렬과 시나리오 | [ta-impact](skills/ta-impact/SKILL.md) |
| 동향 조사 | 기술·시장·제도 변화와 원문 출처 | [ta-horizon](skills/ta-horizon/SKILL.md) |
| 근거 평가 | 증거표, 발견사항, 반증과 불확실성 | [ta-evidence](skills/ta-evidence/SKILL.md) |
| 의견 수렴 | 참여 계획, 질문지, 의견별 조치 기록 | [ta-consultation](skills/ta-consultation/SKILL.md) |
| 대안 비교 | 현상 유지와 대안별 실행 조건, 보고서 | [ta-options](skills/ta-options/SKILL.md) |

[ta-orchestrator](skills/ta-orchestrator/SKILL.md)가 전체 진행과 재개를 맡습니다. [작업 폴더](skills/ta-orchestrator/references/workspace.md)는 평가마다 나눠 사용합니다. 담당자가 범위·중요도·신호 선정과 진행 여부를 결정합니다.

## 의견 수렴

- [참여 계획](skills/ta-consultation/templates/plan.md)에 시민·전문가·관계기관별 선정 기준, 이해충돌, 동의 범위와 미실시 사유를 남깁니다.
- [의견대장](skills/ta-consultation/templates/review.md)에 실제 기록의 위치, 이견, 연결된 영향·발견·대안, 반영 결과와 이유를 적습니다. [보고서](skills/ta-orchestrator/references/report-skeleton.md) 7.1에서 같은 의견 번호로 처리 결과를 찾을 수 있습니다.
- 실제 기록이 없으면 문헌 기반 초안으로 남깁니다. 선택 기능인 [ta-panel](skills/ta-panel/SKILL.md)은 질문을 준비할 때만 사용합니다. AI의 모의 발언은 증거나 참여 실적으로 집계하지 않습니다.
- 내부 원문과 신원 정보는 공개본에서 제외합니다. 기관의 심의·공표 여부는 해당 절차를 담당한 사람이 확인합니다.

## 인계 전 점검

플러그인은 설치 경로에서 도구를 실행할 수 있습니다. 직접 실행하려면 이 저장소를 내려받아 루트에서 Python 3.9 이상으로 실행합니다. 별도 패키지는 필요 없습니다.

```bash
# 새 평가를 시작할 때만 실행합니다. request.md는 의뢰 원문입니다.
python3 skills/ta-orchestrator/scripts/ta_init.py ta --request request.md

# 작성 중인 자료와 인계할 전체 자료를 각각 점검합니다.
python3 skills/ta-orchestrator/scripts/ta_check.py ta --gate all
python3 skills/ta-orchestrator/scripts/ta_check.py ta --final --json
```

`--gate G1`부터 `G6`까지 단계별로 확인할 수 있습니다. `--gate all`은 작성된 단계만 봅니다. `--final`은 전체 평가의 누락된 단계와 단계별 판정서, 근거 번호, 실제 의견 기록과 원자료 파일, 보고서의 의견 번호까지 확인합니다. 필수 오류가 있으면 종료 코드 1을 반환합니다.

이 검사는 자료의 진위, 동의의 유효성, 결론의 타당성이나 승인자의 신원을 보증하지 않습니다. [검토 기준](skills/ta-orchestrator/references/gates.md)에 따라 작성과 독립된 검토자가 원문과 대조합니다.

개발용 시험은 `python3 -m unittest discover -s skills/ta-orchestrator/tests`로 실행합니다. 개선 의견은 비공개 자료를 제외하고 Issues에 남겨 주세요.

## 근거

역할·게이트마다 어느 기관 절차에서 왔는지, 과제별로 무엇을 별도 확인하는지는 [skills/ta-orchestrator/references/basis.md](skills/ta-orchestrator/references/basis.md)에 있습니다. 주요 원문:

- GAO, *Technology Assessment Design Handbook*(GAO-21-347G, 2021)
- GAO, *Generative AI's Environmental and Human Effects*(GAO-25-107172, 2025) · *Science & Tech Spotlight: AI Agents*(GAO-25-108519, 2025) · *On the Horizon*(GAO-25-107542, 2024)
- KISTEP, 「2025년 기술영향평가」(대상기술: AI 에이전트) · 「2024년 기술영향평가」(안전·신뢰 AI)
- 「과학기술기본법」 제14조와 시행령 제23조 · 「인공지능기본법」 제35조와 시행령 제28조
- EU JRC, *Scanning Deep Tech Horizons*(2023) · European Commission, *Better Regulation Toolbox* Tool #18

## 라이선스

MIT. 인용한 보고서의 이용 조건은 각 원문을 따릅니다(GAO는 미국 정부 저작물, KISTEP 보고서는 공공누리 표시가 없어 인용·요약만).
