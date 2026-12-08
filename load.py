"""데이터 불러오기 (담당: 팀원 1 / 브랜치: feature/load)"""
import pandas as pd


def load_data(path="data/ai4i2020.csv"):
    """CSV 파일을 읽어서 DataFrame으로 돌려줍니다."""
    # TODO: pd.read_csv로 파일 읽기
    # TODO: 파일이 없을 때 알아보기 쉬운 에러 메시지 출력
    raise NotImplementedError


def print_info(df):
    """행·열 개수, 컬럼 타입, 결측치 개수, 고장 비율을 출력합니다."""
    # TODO: df.shape, df.dtypes, df.isnull().sum() 출력
    # TODO: 'Machine failure' 컬럼의 고장 비율 출력
    raise NotImplementedError
