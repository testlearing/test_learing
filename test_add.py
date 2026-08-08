
import pytest

# 你刚才的
def test_add():
    assert 1 + 1 == 2

# 新增参数化测试（多组数据）
@pytest.mark.parametrize("a,b,expected", [
    (1, 2, 3),
    (0, 0, 0),
    (-1, 1, 0),
    (10, -5, 5),
])
def test_add_multiple(a, b, expected):
    assert a + b == expected