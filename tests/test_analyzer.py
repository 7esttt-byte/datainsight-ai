"""Tests for Data Analyzer"""

import pandas as pd
from datainsight.analyzer import DataAnalyzer


def test_analyzer():
    analyzer = DataAnalyzer()
    df = pd.DataFrame({"a": [1, 2], "b": [3, 4]})
    result = analyzer.analyze(df)
    assert result['rows'] == 2
