from app.rules import HELPERS


def _f():
    assert 'requires_manual_approval' in HELPERS, 'helper requires_manual_approval is not registered'
    return HELPERS['requires_manual_approval']['fn']


def test_requires_manual_approval_example_0():
    assert _f()(**{'refund_amount_cents': 20000}) == False

def test_requires_manual_approval_example_1():
    assert _f()(**{'refund_amount_cents': 25000}) == True

def test_requires_manual_approval_example_2():
    assert _f()(**{'refund_amount_cents': 30000}) == True


# --- examiner's edge cases ---
def test_manual_approval_zero_amount():
    result = _f()(refund_amount_cents=0)
    assert result is False
    assert isinstance(result, bool)


def test_manual_approval_just_below_limit():
    result = _f()(refund_amount_cents=24_999)
    assert result is False
    assert isinstance(result, bool)


def test_manual_approval_at_limit():
    result = _f()(refund_amount_cents=25_000)
    assert result is True
    assert isinstance(result, bool)


def test_manual_approval_just_above_limit():
    result = _f()(refund_amount_cents=25_001)
    assert result is True
    assert isinstance(result, bool)


def test_manual_approval_typical_below_limit():
    result = _f()(refund_amount_cents=20_000)
    assert result is False
    assert isinstance(result, bool)


def test_manual_approval_typical_above_limit():
    result = _f()(refund_amount_cents=30_000)
    assert result is True
    assert isinstance(result, bool)
