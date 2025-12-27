import pytest
import os
from src.analyzer import CodeAnalyzer

@pytest.fixture
def bad_code_file(tmp_path):
    d = tmp_path / "subdir"
    d.mkdir()
    p = d / "bad.py"
    # Функция без докстринга и с кучей аргументов
    content = """
def bad_function(a, b, c, d, e, f):
    print(a)
    return a + b
"""
    p.write_text(content, encoding="utf-8")
    return str(p)

def test_no_issues_on_good_code(tmp_path):
    p = tmp_path / "good.py"
    p.write_text('def good(a):\n    """Docstring here."""\n    return a', encoding="utf-8")
    
    analyzer = CodeAnalyzer()
    analyzer.check_file(str(p))
    assert len(analyzer.results["issues"]) == 0

def test_detects_missing_docstring(bad_code_file):
    analyzer = CodeAnalyzer()
    analyzer.check_file(bad_code_file)
    report = analyzer.get_report()
    assert "не имеет docstring" in report

def test_detects_too_many_args(bad_code_file):
    analyzer = CodeAnalyzer()
    analyzer.check_file(bad_code_file)
    report = analyzer.get_report()
    assert "слишком много аргументов" in report
