from app.rules import HELPERS


def _f():
    assert 'check_handoff_criteria' in HELPERS, 'helper check_handoff_criteria is not registered'
    return HELPERS['check_handoff_criteria']['fn']


def test_check_handoff_criteria_example_0():
    assert _f()(**{'is_safety_incident': False, 'is_legal_threat': False, 'is_dispute': False, 'returns_in_90_days': 2}) == False

def test_check_handoff_criteria_example_1():
    assert _f()(**{'is_safety_incident': True, 'is_legal_threat': False, 'is_dispute': False, 'returns_in_90_days': 0}) == True

def test_check_handoff_criteria_example_2():
    assert _f()(**{'is_safety_incident': False, 'is_legal_threat': False, 'is_dispute': False, 'returns_in_90_days': 4}) == True


# --- examiner's edge cases ---
def test_all_false_zero_returns():
    assert _f()(is_safety_incident=False,
                is_legal_threat=False,
                is_dispute=False,
                returns_in_90_days=0) is False


def test_safety_incident_triggers():
    assert _f()(is_safety_incident=True,
                is_legal_threat=False,
                is_dispute=False,
                returns_in_90_days=0) is True


def test_legal_threat_triggers():
    assert _f()(is_safety_incident=False,
                is_legal_threat=True,
                is_dispute=False,
                returns_in_90_days=0) is True


def test_dispute_triggers():
    assert _f()(is_safety_incident=False,
                is_legal_threat=False,
                is_dispute=True,
                returns_in_90_days=0) is True


def test_returns_below_threshold():
    # 3 returns is NOT >3, should not trigger handoff
    assert _f()(is_safety_incident=False,
                is_legal_threat=False,
                is_dispute=False,
                returns_in_90_days=3) is False


def test_returns_at_threshold_plus_one():
    # 4 returns is >3, should trigger handoff
    assert _f()(is_safety_incident=False,
                is_legal_threat=False,
                is_dispute=False,
                returns_in_90_days=4) is True


def test_returns_negative_value():
    # Negative counts are not >3, should not trigger handoff
    assert _f()(is_safety_incident=False,
                is_legal_threat=False,
                is_dispute=False,
                returns_in_90_days=-1) is False


def test_multiple_flags_true():
    # Any true flag should cause handoff regardless of returns count
    assert _f()(is_safety_incident=True,
                is_legal_threat=True,
                is_dispute=True,
                returns_in_90_days=2) is True


def test_high_returns_without_flags():
    # >3 returns alone should trigger handoff
    assert _f()(is_safety_incident=False,
                is_legal_threat=False,
                is_dispute=False,
                returns_in_90_days=5) is True


def test_low_returns_without_flags():
    # Fewer than 4 returns and no flags should not trigger handoff
    assert _f()(is_safety_incident=False,
                is_legal_threat=False,
                is_dispute=False,
                returns_in_90_days=2) is False
