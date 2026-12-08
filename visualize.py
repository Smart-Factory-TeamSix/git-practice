"""시각화 (담당: 팀원 3 / 브랜치: feature/visualize)"""
import os

import matplotlib.pyplot as plt

OUTPUT_DIR = "outputs"


def plot_failure_ratio(df):
    """정상/고장 개수를 막대그래프로 그려 outputs/failure_ratio.png로 저장합니다."""
    # TODO: df["failure"].value_counts()로 막대그래프
    # TODO: os.makedirs(OUTPUT_DIR, exist_ok=True) 후 저장
    raise NotImplementedError


def plot_feature_by_failure(df, col):
    """정상/고장 그룹의 col 분포를 비교해 outputs/{col}_by_failure.png로 저장합니다."""
    # TODO: failure 값(0, 1)별로 col 분포 비교 (boxplot 또는 히스토그램)
    raise NotImplementedError
