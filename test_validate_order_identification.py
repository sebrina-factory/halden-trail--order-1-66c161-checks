from app.rules import HELPERS


def _f():
    assert 'validate_order_identification' in HELPERS, 'helper validate_order_identification is not registered'
    return HELPERS['validate_order_identification']['fn']


def test_validate_order_identification_example_0():
    assert _f()(**{'order_id': '123', 'email': 'test@example.com'}) == True

def test_validate_order_identification_example_1():
    assert _f()(**{'order_id': '', 'email': 'test@example.com'}) == False

def test_validate_order_identification_example_2():
    assert _f()(**{'order_id': '123', 'email': ''}) == False


# --- examiner's edge cases ---
def test_identification_all_valid():
    assert _f()(order_id="ABC123", email="user@example.com") is True


def test_identification_empty_order_id():
    assert _f()(order_id="", email="user@example.com") is False


def test_identification_empty_email():
    assert _f()(order_id="ABC123", email="") is False


def test_identification_both_empty():
    assert _f()(order_id="", email="") is False


def test_identification_whitespace_order_id():
    # whitespace is not empty, should be treated as a provided value
    assert _f()(order_id="   ", email="user@example.com") is True


def test_identification_whitespace_email():
    # whitespace is not empty, should be treated as a provided value
    assert _f()(order_id="ABC123", email="   ") is True


def test_identification_long_strings():
    long_id = "X" * 10_000
    long_email = ("a" * 5000) + "@example.com"
    assert _f()(order_id=long_id, email=long_email) is True


def test_identification_non_string_order_id():
    try:
        _f()(order_id=12345, email="user@example.com")
    except Exception as e:
        assert isinstance(e, TypeError)
    else:
        assert False, "Expected TypeError for non‑string order_id"


def test_identification_non_string_email():
    try:
        _f()(order_id="ABC123", email=98765)
    except Exception as e:
        assert isinstance(e, TypeError)
    else:
        assert False, "Expected TypeError for non‑string email"


def test_identification_none_order_id():
    try:
        _f()(order_id=None, email="user@example.com")
    except Exception as e:
        assert isinstance(e, TypeError)
    else:
        assert False, "Expected TypeError for None order_id"


def test_identification_none_email():
    try:
        _f()(order_id="ABC123", email=None)
    except Exception as e:
        assert isinstance(e, TypeError)
    else:
        assert False, "Expected TypeError for None email"
