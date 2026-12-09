# 설비 고장 데이터 분석 (Git 협업 연습)

Smart-Factory-TeamSix의 Git 협업 연습 레포입니다.
1월 팀 프로젝트 전에 브랜치, PR, 이슈 흐름을 직접 돌려보는 것이 목표입니다.

각자 같은 데이터로 분석 질문 하나씩 맡아 개인 노트북을 만들고, 마지막에 `main.ipynb` 하나로 합칩니다.

## 데이터

- **AI4I 2020 Predictive Maintenance Dataset** (UCI Machine Learning Repository)
- 실제 설비 데이터를 본떠 만든 **합성 데이터**입니다. 10,000행 × 14열, 한 행이 제품 1개의 공정 기록입니다.
- 파일 위치: `data/ai4i2020.csv`

## 폴더 구조

```
data/ai4i2020.csv         원본 데이터 (수정하지 않음)
notebooks/00_template.ipynb   개인 노트북 템플릿 (수정하지 않음)
notebooks/01_아이디.ipynb      개인 분석 노트북 (각자 하나)
tools/merge_notebooks.py  개인 노트북을 main.ipynb로 합치는 도구
main.ipynb                최종 결과 (4단계에서 생성)
```

## 진행 순서

| 단계 | 할 일 | 연습하는 것 |
|---|---|---|
| 1. 주제 정하기 | 아래 후보에서 고르거나 직접 정함 | |
| 2. 이슈 등록 | 기능 제안 템플릿으로 `[FEAT] 분석: 질문` 등록, 본인을 Assignee로 지정 | 이슈 |
| 3. 분석·push | 내 브랜치에서 내 노트북만 작성 → develop으로 PR, 본문에 `Closes #번호` | 브랜치, 커밋, PR, 리뷰 |
| 4. 합치기 | 전인재(dlswo0120)가 `main.ipynb`로 합쳐 PR | 머지, 최신화 |

이 사이클을 두 번 돌립니다. 두 번째는 리뷰하면서 찾은 문제를 버그 이슈로 올리고 `fix/#번호` 브랜치로 고쳐 봅니다.

## 담당

| 번호 | GitHub 아이디 | 브랜치 | 노트북 파일 | 분석 질문 |
|---|---|---|---|---|
| 01 | dlswo0120 (전인재) | `feature/dlswo0120` | `notebooks/01_dlswo0120.ipynb` | 이슈에서 정함 |
| 02 | hadongreentea | `feature/hadongreentea` | `notebooks/02_hadongreentea.ipynb` | 이슈에서 정함 |
| 03 | jlhl1009 | `feature/jlhl1009` | `notebooks/03_jlhl1009.ipynb` | 이슈에서 정함 |
| 04 | minakta | `feature/minakta` | `notebooks/04_minakta.ipynb` | 이슈에서 정함 |
| 05 | gksgofka4173-lgtm | `feature/gksgofka4173-lgtm` | `notebooks/05_gksgofka4173-lgtm.ipynb` | 이슈에서 정함 |
| 06 | hibixby001-commits | `feature/hibixby001-commits` | `notebooks/06_hibixby001-commits.ipynb` | 이슈에서 정함 |

번호는 `main.ipynb`에 합쳐지는 순서입니다.

## 분석 주제 후보

먼저 이슈를 등록한 사람이 그 주제를 가져갑니다. 겹치지 않게 등록 전에 이슈 목록을 확인해 주세요.

| 번호 | 분석 질문 | 쓰는 컬럼 |
|---|---|---|
| A | 제품 품질 등급(L/M/H)에 따라 고장률이 다른가? | `type`, `failure` |
| B | 고장 유형(TWF·HDF·PWF·OSF·RNF)별 건수와 비중은? 고장 여부와 유형 표시가 어긋나는 행이 있는가? | `failure`, `twf`~`rnf` |
| C | 공구 마모 시간이 길수록 고장률이 높아지는가? | `tool_wear`, `failure`, `twf`, `osf` |
| D | 공정 온도와 공기 온도의 차이가 작을 때 열 방산 고장(HDF)이 많은가? | `air_temp`, `process_temp`, `hdf` |
| E | 회전 속도와 토크로 구한 출력(W)이 너무 낮거나 높을 때 전력 고장(PWF)이 생기는가? | `rpm`, `torque`, `pwf` |
| F | 정상 그룹과 고장 그룹의 센서 값(온도, 속도, 토크, 마모)은 어떻게 다른가? | 센서 5개, `failure` |
| G | 센서 변수끼리는 서로 얼마나 관련 있는가? | 센서 5개 |
| H | 회전 속도와 토크를 함께 볼 때 고장은 어느 영역에 몰려 있는가? | `rpm`, `torque`, `failure` |

## 노트북 작성 규칙

- `notebooks/00_template.ipynb`를 복사해서 `번호_아이디.ipynb`로 이름을 바꿔 씁니다.
- **내 노트북 파일만 고칩니다.** 같은 ipynb를 두 사람이 고치면 충돌이 나고 해결하기 어렵습니다.
- 맨 앞 "0. 공통 준비" 셀 두 개는 고치지 않습니다. 합칠 때 한 번만 들어갑니다.
- 컬럼명은 공통 준비 셀에서 바꾼 이름(`type`, `air_temp`, `failure` 등)을 씁니다.
- 그래프에는 제목, 축 이름, 단위를 넣고, 그룹을 비교할 때는 n을 적습니다.
- 관찰 사실과 해석을 나눠 적습니다. 합성 데이터라서 원인을 단정하지 않습니다.

## 실행 방법

```bash
pip install -r requirements.txt
```

VS Code에서 File → Open Folder로 `git-practice` 폴더 전체를 엽니다.
노트북을 열고 오른쪽 위 Select Kernel에서 위 패키지를 설치한 Python을 고른 뒤, 위에서부터 실행합니다.
필요하면 VS Code 확장에서 Python과 Jupyter를 설치합니다.

### 합치기 (4단계, 전인재)

```bash
git checkout develop
git pull
git checkout -b feature/merge-main
python tools/merge_notebooks.py
```

`main.ipynb`가 만들어지면 위에서부터 한 번 실행해 에러가 없는지 확인하고 PR을 올립니다.

## 협업 규칙

### 브랜치

```
main                 최종본 (직접 push 금지)
develop              모두의 작업을 모으는 브랜치 (기본 브랜치, 직접 push 금지)
feature/아이디         개인 분석
feature/merge-main   합치기
fix/#이슈번호-설명      버그 수정
```

### 작업 순서

```bash
git clone https://github.com/Smart-Factory-TeamSix/git-practice.git
cd git-practice
git checkout develop
git pull
git checkout -b feature/hadongreentea
# notebooks/00_template.ipynb 를 복사해 내 노트북 작성
git add notebooks/02_hadongreentea.ipynb
git commit -m "feat: 품질 등급별 고장률 분석"
git push origin feature/hadongreentea
```

push한 뒤 GitHub에서 `develop` 방향으로 PR을 만들고, 다른 팀원 1명에게 승인을 받은 뒤 머지합니다.

### 커밋 메시지

| 접두어 | 의미 |
|---|---|
| `feat:` | 분석·기능 추가 |
| `fix:` | 버그 수정 |
| `docs:` | 문서 수정 |
| `refactor:` | 결과는 같고 코드만 정리 |

### 이슈

- 분석 주제나 버그, 제안은 이슈 템플릿으로 등록하고 담당자를 지정합니다.
- 해결하는 PR 본문에 `Closes #이슈번호`를 적으면 develop에 머지될 때 이슈가 자동으로 닫힙니다.

### AI 사용

AI로 작성한 코드는 PR 설명에 어느 부분을 AI로 만들었고 무엇을 직접 고쳤는지 적습니다.
