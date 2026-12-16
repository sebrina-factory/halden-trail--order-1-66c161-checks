from app.rules import HELPERS


def _f():
    assert 'calculate_net_refund' in HELPERS, 'helper calculate_net_refund is not registered'
    return HELPERS['calculate_net_refund']['fn']


def test_calculate_net_refund_example_0():
    assert _f()(**{'item_price_cents': 5000, 'previous_refunds_cents': 0, 'is_halden_error': True}) == 5000

def test_calculate_net_refund_example_1():
    assert _f()(**{'item_price_cents': 5000, 'previous_refunds_cents': 0, 'is_halden_error': False}) == 4200

def test_calculate_net_refund_example_2():
    assert _f()(**{'item_price_cents': 5000, 'previous_refunds_cents': 4000, 'is_halden_error': False}) == 200


# --- examiner's edge cases ---
def test_full_refund_when_halden_error_true():
    result = _f()(item_price_cents=5000, previous_refunds_cents=0, is_halden_error=True)
    assert result == 5000


def test_label_fee_deducted_when_not_halden_error():
    result = _f()(item_price_cents=5000, previous_refunds_cents=0, is_halden_error=False)
    assert result == 4200


def test_fee_exceeds_remaining_amount_results_in_zero():
    # remaining after previous refunds is less than the label fee
    result = _f()(item_price_cents=700, previous_refunds_cents=0, is_halden_error=False)
    assert result == 0


def test_previous_refunds_reduce_refund_before_fee():
    # base amount after previous refunds is exactly the fee
    result = _f()(item_price_cents=1800, previous_refunds_cents=1000, is_halden_error=False)
    assert result == 0


def test_previous_refunds_partial_then_fee():
    # base amount after previous refunds larger than fee
    result = _f()(item_price_cents=5000, previous_refunds_cents=3000, is_halden_error=False)
    assert result == 1200


def test_previous_refunds_equal_item_price_results_in_zero():
    result = _f()(item_price_cents=5000, previous_refunds_cents=5000, is_halden_error=False)
    assert result == 0


def test_previous_refunds_exceed_item_price_results_in_zero():
    result = _f()(item_price_cents=5000, previous_refunds_cents=6000, is_halden_error=False)
    assert result == 0


def test_exact_fee_boundary_without_halden_error():
    # remaining amount after previous refunds equals the label fee
    result = _f()(item_price_cents=1800, previous_refunds_cents=1000, is_halden_error=False)
    assert result == 0


def test_exact_fee_boundary_with_halden_error():
    # same numbers but error flag true, so no fee deducted
    result = _f()(item_price_cents=1800, previous_refunds_cents=1000, is_halden_error=True)
    assert result == 800


def test_zero_item_price_always_returns_zero():
    result = _f()(item_price_cents=0, previous_refunds_cents=0, is_halden_error=False)
    assert result == 0
