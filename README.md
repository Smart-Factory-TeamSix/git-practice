# 설비 고장 데이터 미니 EDA 파이프라인

Smart-Factory-TeamSix의 Git 협업 연습 레포입니다.
1월 팀 프로젝트 전에 브랜치, PR, 이슈 흐름을 한 번 돌려보는 것이 목표입니다.

## 데이터

- **AI4I 2020 Predictive Maintenance Dataset** (UCI Machine Learning Repository)
- 제조 설비 센서 값과 고장 여부가 담긴 약 1만 행 데이터입니다.
- 파일 위치: `data/ai4i2020.csv`

## 실행 방법

```bash
pip install -r requirements.txt
python main.py
```

그래프는 `outputs/` 폴더에 저장됩니다.

## 담당

| 담당 | 브랜치 | 파일 | 내용 |
|---|---|---|---|
| 전인재 | `feature/main` | `main.py`, README | 전체 연결, 실행 방법 정리 |
| 팀원 1 | `feature/load` | `load.py` | CSV 불러오기, 기본 정보 출력 |
| 팀원 2 | `feature/preprocess` | `preprocess.py` | 컬럼명 정리, 이상치 확인 |
| 팀원 3 | `feature/visualize` | `visualize.py` | 고장/정상 비교 그래프 |
| 팀원 4 (추가 예정) | `feature/stats` | `stats.py` | 고장 유형별 통계 |
| 팀원 5 (추가 예정) | `feature/model` | `model.py` | 간단한 고장 분류 모델 |

## 함수 약속

각 파일의 함수 이름과 입출력은 아래처럼 맞춥니다. 이름을 바꾸고 싶으면 이슈로 먼저 이야기합니다.

| 파일 | 함수 | 입력 | 출력 |
|---|---|---|---|
| `load.py` | `load_data(path)` | CSV 경로 | DataFrame |
| `load.py` | `print_info(df)` | DataFrame | 없음 (출력만) |
| `preprocess.py` | `preprocess(df)` | 원본 DataFrame | 정리된 DataFrame |
| `preprocess.py` | `check_outliers(df)` | 정리된 DataFrame | `{컬럼명: 이상치 개수}` |
| `visualize.py` | `plot_failure_ratio(df)` | 정리된 DataFrame | 그래프 파일 저장 |
| `visualize.py` | `plot_feature_by_failure(df, col)` | 정리된 DataFrame, 컬럼명 | 그래프 파일 저장 |

### 컬럼명 규칙 (`preprocess` 이후)

| 원본 컬럼 | 바꾼 이름 |
|---|---|
| Type | `type` |
| Air temperature [K] | `air_temp` |
| Process temperature [K] | `process_temp` |
| Rotational speed [rpm] | `rpm` |
| Torque [Nm] | `torque` |
| Tool wear [min] | `tool_wear` |
| Machine failure | `failure` |
| TWF, HDF, PWF, OSF, RNF | `twf`, `hdf`, `pwf`, `osf`, `rnf` |

`UDI`, `Product ID`는 분석에 쓰지 않으므로 제거합니다.

## 협업 규칙

### 브랜치

```
main        최종본 (직접 push 금지)
develop     기능을 모으는 브랜치 (기본 브랜치)
feature/기능명      새 기능
fix/#이슈번호-설명   버그 수정
```

### 작업 순서

```bash
git clone https://github.com/Smart-Factory-TeamSix/git-practice.git
cd git-practice
git checkout develop
git pull
git checkout -b feature/load
# 코드 작성
git add .
git commit -m "feat: load_data 함수 구현"
git push origin feature/load
```

push한 뒤 GitHub에서 `develop` 방향으로 PR을 만들고, 다른 팀원 1명에게 리뷰를 받은 뒤 머지합니다.

### 커밋 메시지

| 접두어 | 의미 |
|---|---|
| `feat:` | 기능 추가 |
| `fix:` | 버그 수정 |
| `docs:` | 문서 수정 |
| `refactor:` | 동작은 같고 코드 구조만 변경 |

### 이슈

- 버그나 제안이 있으면 이슈 템플릿으로 등록하고 담당자를 지정합니다.
- 해결하는 PR 본문에 `Closes #이슈번호`를 적으면 머지할 때 이슈가 자동으로 닫힙니다.

### AI 사용

AI로 작성한 코드는 PR 설명에 어느 부분을 AI로 만들었고 무엇을 직접 고쳤는지 적습니다.
