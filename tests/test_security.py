from security import check_code

def test_safe_code():
    result = check_code("print('Merhaba')")
    assert result["safe"] is True

def test_dangerous_code():
    result = check_code("rm -rf /")
    assert result["safe"] is False
    assert len(result["warnings"]) > 0
