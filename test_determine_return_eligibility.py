from app.rules import HELPERS


def _f():
    assert 'determine_return_eligibility' in HELPERS, 'helper determine_return_eligibility is not registered'
    return HELPERS['determine_return_eligibility']['fn']


def test_determine_return_eligibility_example_0():
    assert _f()(**{'days_since_delivery': 15, 'is_defective': False}) == 'full_refund'

def test_determine_return_eligibility_example_1():
    assert _f()(**{'days_since_delivery': 45, 'is_defective': False}) == 'store_credit_or_exchange'

def test_determine_return_eligibility_example_2():
    assert _f()(**{'days_since_delivery': 100, 'is_defective': True}) == 'replacement_or_refund'

def test_determine_return_eligibility_example_3():
    assert _f()(**{'days_since_delivery': 400, 'is_defective': False}) == 'denied'


# --- examiner's edge cases ---
def test_full_refund_at_day_zero():
    assert _f()(days_since_delivery=0, is_defective=False) == "full_refund"


def test_full_refund_before_window_limit():
    assert _f()(days_since_delivery=29, is_defective=False) == "full_refund"


def test_full_refund_on_window_limit():
    assert _f()(days_since_delivery=30, is_defective=False) == "full_refund"


def test_full_refund_day_before_late_returns():
    # day 30 is still full refund, day 31 should not be
    assert _f()(days_since_delivery=30, is_defective=False) == "full_refund"
    assert _f()(days_since_delivery=31, is_defective=False) != "full_refund"


def test_store_credit_before_start():
    # day 30 is still full refund, not store credit
    assert _f()(days_since_delivery=30, is_defective=False) != "store_credit_or_exchange"


def test_store_credit_on_start():
    assert _f()(days_since_delivery=31, is_defective=False) == "store_credit_or_exchange"


def test_store_credit_before_end():
    assert _f()(days_since_delivery=59, is_defective=False) == "store_credit_or_exchange"


def test_store_credit_on_end():
    assert _f()(days_since_delivery=60, is_defective=False) == "store_credit_or_exchange"


def test_store_credit_day_after_end():
    assert _f()(days_since_delivery=61, is_defective=False) == "denied"


def test_defect_on_day_zero_overrides_window():
    assert _f()(days_since_delivery=0, is_defective=True) == "replacement_or_refund"


def test_defect_before_full_refund_limit():
    assert _f()(days_since_delivery=15, is_defective=True) == "replacement_or_refund"


def test_defect_during_late_return_window():
    assert _f()(days_since_delivery=45, is_defective=True) == "replacement_or_refund"


def test_defect_on_last_allowed_day():
    assert _f()(days_since_delivery=365, is_defective=True) == "replacement_or_refund"


def test_defect_day_after_allowed_window():
    assert _f()(days_since_delivery=366, is_defective=True) == "denied"


def test_non_defect_day_after_all_windows():
    assert _f()(days_since_delivery=400, is_defective=False) == "denied"


def test_non_defect_day_just_before_denial():
    # day 60 is still store credit, day 61 moves to denied
    assert _f()(days_since_delivery=60, is_defective=False) == "store_credit_or_exchange"
    assert _f()(days_since_delivery=61, is_defective=False) == "denied"
