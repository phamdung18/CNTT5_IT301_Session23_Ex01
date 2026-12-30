from doanh_thu_ngay import answer_all, build_prefix, period_total


REVENUE = [42, 38, 51, 60, 75, 80, 47, 39, 55, 63]


def test_build_prefix_has_zero_and_all_partial_sums():
    assert build_prefix(REVENUE) == [0, 42, 80, 131, 191, 266, 346, 393, 432, 487, 550]


def test_one_day_at_beginning_and_end():
    prefix = build_prefix(REVENUE)
    assert period_total(prefix, 1, 1) == 42
    assert period_total(prefix, 10, 10) == 63


def test_periods_including_adjacent_days_and_full_period():
    prefix = build_prefix(REVENUE)
    assert period_total(prefix, 3, 5) == 186
    assert period_total(prefix, 4, 5) == 135
    assert period_total(prefix, 1, 10) == 550


def test_answer_all_matches_expected_lines():
    queries = [(1, 10), (3, 5), (7, 7), (1, 1), (10, 10)]
    assert answer_all(REVENUE, queries) == [
        "Ngày 1 đến 10: 550 triệu đồng",
        "Ngày 3 đến 5: 186 triệu đồng",
        "Ngày 7 đến 7: 47 triệu đồng",
        "Ngày 1 đến 1: 42 triệu đồng",
        "Ngày 10 đến 10: 63 triệu đồng",
    ]


def test_empty_queries_returns_empty_list():
    assert answer_all(REVENUE, []) == []
