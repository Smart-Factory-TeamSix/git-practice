"""전처리 (담당: 팀원 2 / 브랜치: feature/preprocess)"""
import pandas as pd

# README의 컬럼명 규칙과 같게 유지합니다.
RENAME_MAP = {
    "Type": "type",
    "Air temperature [K]": "air_temp",
    "Process temperature [K]": "process_temp",
    "Rotational speed [rpm]": "rpm",
    "Torque [Nm]": "torque",
    "Tool wear [min]": "tool_wear",
    "Machine failure": "failure",
    "TWF": "twf",
    "HDF": "hdf",
    "PWF": "pwf",
    "OSF": "osf",
    "RNF": "rnf",
}

DROP_COLUMNS = ["UDI", "Product ID"]


def preprocess(df):
    """불필요한 컬럼을 빼고 컬럼명을 바꾼 DataFrame을 돌려줍니다."""
    # TODO: DROP_COLUMNS 제거
    # TODO: RENAME_MAP으로 컬럼명 변경
    # TODO: 원본 df를 직접 바꾸지 않도록 복사본 사용
    raise NotImplementedError


def check_outliers(df):
    """숫자 컬럼별 IQR 기준 이상치 개수를 {컬럼명: 개수}로 돌려줍니다."""
    # TODO: air_temp, process_temp, rpm, torque, tool_wear 대상
    # TODO: Q1 - 1.5*IQR 미만, Q3 + 1.5*IQR 초과를 이상치로 계산
    raise NotImplementedError
