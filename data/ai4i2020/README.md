# AI4I 2020 Predictive Maintenance Dataset

**용도: DL Day1~2 (정형 데이터 분류 · 불균형 처리) — 1순위**

| 항목 | 값 |
|---|---|
| 출처 | UCI ML Repository dataset 601 (DOI 10.24432/C5HS5C) |
| 라이선스 | **CC BY 4.0** — 출처만 표기하면 교육 사용 제약 없음 |
| 내려받은 날 | 2026-10-11 |
| 받은 경로 | `https://archive.ics.uci.edu/static/public/601/ai4i+2020+predictive+maintenance+dataset.zip` (계정 불필요, 직접 다운로드) |
| 파일 | `ai4i2020.csv` (510KB) |

## 실제 내용 (직접 확인함)

- **10,000행 × 14컬럼**
- 입력 특성 6개: `Air temperature [K]`, `Process temperature [K]`, `Rotational speed [rpm]`, **`Torque [Nm]`**, **`Tool wear [min]`**, `Type`(제품등급 L/M/H)
- 제품등급 분포: L 6,000 / M 2,997 / H 1,003
- 라벨: `Machine failure` — **339건 (3.4%)**
- 고장 유형 5종: 공구마모 TWF 46 / 방열 HDF 115 / 전력 PWF 95 / 과부하 OSF 98 / 무작위 RNF 19
- **결측치 없음.** 그대로 쓸 수 있다

## 수업에 쓰는 방식

1. **컬럼 6개 전부 물리적 의미가 있다.** 비전공자에게 "이 숫자가 무엇인지" 전부 설명할 수 있다 — 수준 A 과정에서 가장 중요한 조건이다.
2. **`Torque [Nm]`와 `Tool wear [min]`가 과정의 토크 렌치 체결 판정 시나리오와 직결된다.**
3. 난이도 단계: 이진 분류(Day1) → 불균형 처리(Day2, 3.4%) → 다중 분류(고장 유형 5종, 여유 있을 때)
4. Day2의 Recall·Precision·PR-AUC 수업에 적합 — 3.4%면 "전부 정상"이라 답해도 정확도 96.6%가 나온다
5. LangChain Day6의 센서 조회 도구 실습에 이 CSV를 재사용

## 주의

- 실데이터를 반영해 만든 **합성 데이터**다. 패턴이 현실보다 깔끔하다.
- 무작위 고장 RNF 19건은 설명 불가능한 노이즈다. 모델이 못 맞히는 것이 정상 — 수업에서 이걸 성능 문제로 다루지 않는다.
- 노트북에 출처 표기를 남긴다(CC BY 4.0의 유일한 조건).
