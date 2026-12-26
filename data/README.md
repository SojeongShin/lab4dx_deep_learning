# 함께 제공하는 실습 데이터

- `cmapss_fd001_ready.csv`: 항공기 엔진 FD001의 센서 열, 잔여 수명, 분류 정답을 준비한 표. 4·5일차 노트북이 각각 직접 읽습니다.
- `seoul_bike_hourly.csv`: 서울시 공유자전거 시간별 대여 건수와 날씨(2017-12 ~ 2018-11, 8,760행). 4일차 노트북이 읽고, `실습/자전거대여LSTM-5`는 자기 폴더 `data/`의 사본을 읽습니다. 원본: [UCI Seoul Bike Sharing Demand](https://archive.ics.uci.edu/dataset/560/seoul+bike+sharing+demand), CC BY 4.0.
- `ai4i2020/`: 3일차 노트북이 읽는 AI4I 2020 설비 고장 기록입니다.
- `cycle_time/`: 판재 절곡 공정 하나의 사이클타임 90일 기록과 정비팀 사건 기록. 36·45·52일째 일시 급등, 60일째 자재 로트 변경과 함께 계단 상승.
- `fan_motor/`, `cycle_time/`, `inspection_notes/`: 미니 실습용 합성 데이터. 각각 `실습/P09_팬모터고장경보-5`, `실습/P11_사이클타임경보-4`, `실습/P02_점검일지유사사례-11`에서 씁니다. 실습 노트북은 자기 폴더의 `data/`에 복사해 둔 사본을 읽으므로, 여기 파일을 고치면 실습 폴더 쪽도 함께 고쳐야 합니다. 미니 실습에 필요한 파일만 두었습니다. 교육용으로 열 이름을 한글로 바꿨습니다(예: `cycle_time_s` → `사이클타임_초`).

원본 AI4I 데이터: [UCI AI4I 2020 Predictive Maintenance Dataset](https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset), CC BY 4.0.

## 따로 내려받는 데이터

아래 두 폴더는 용량이 커서 저장소에 넣지 않았습니다. [구글 드라이브](https://drive.google.com/file/d/1uaWocRv6teA40YFay6mwRd-jAtMa5d4t/view?usp=sharing)에 압축 파일 하나로 올려 두었습니다. 6~9번 노트북 앞쪽의 "데이터 내려받기" 셀을 실행하면 자동으로 받아 이 `data/` 폴더 안에 풉니다. 이미 있으면 다시 받지 않습니다.

| 폴더 | 크기 | 쓰는 곳 |
|---|---|---|
| `welding_defect/` | 약 110MB | 용접 결함 사진. 이미지 분류, 전이학습, 객체탐지 노트북(6~9번, 8번 부록) |
| `surface_defect/` | 약 80MB | 금속 표면 결함 사진. 이미지 분류와 탐지 실습 |

풀고 나면 아래 모양이어야 합니다. 압축 파일 이름으로 된 폴더가 한 단계 더 생겼다면 두 폴더를 `data/` 바로 아래로 옮깁니다.

```text
data/
  welding_defect/
    train/   valid/   test/   data.yaml
  surface_defect/
    classification/   detection/
```
