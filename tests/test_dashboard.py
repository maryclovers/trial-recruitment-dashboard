import sys
from pathlib import Path

import numpy as np
import pandas as pd
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))
from forecast import by_hospital, countries, finish, forecast

ENROLMENT = pd.read_csv(ROOT / "data/enrolment.csv", parse_dates=["week"])


def made_up(*hospitals):
    """each hospital is (name, patients every week, weeks open)."""
    return pd.DataFrame([(name, "x", pd.Timestamp("2026-01-05") + pd.Timedelta(weeks=w), rate) for name, rate, weeks in hospitals for w in range(weeks)],
                        columns=["hospital", "country", "week", "patients"])


def test_every_patient_is_counted():
    assert by_hospital(ENROLMENT)["patients"].sum() == ENROLMENT["patients"].sum()


def test_a_steady_trial_finishes_when_it_should():
    # 4 hospitals, 2 a week each, 160 done, 80 to go, so 10 more weeks
    total = forecast(made_up(*[(c, 2, 20) for c in "abcd"]), 240)
    best, middle, worst = finish(total, 240, "2026-05-18")
    assert abs((middle - pd.Timestamp("2026-05-18")).days / 7 - 10) <= 1 and best <= middle <= worst


def test_more_hospitals_never_make_it_slower():
    ends = [finish(forecast(ENROLMENT, 300, n), 300, "2026-12-21")[1] for n in (0, 5, 15, 30)]
    assert ends == sorted(ends, reverse=True) and ends[0] > ends[-1]


def test_new_hospitals_do_nothing_before_they_open():
    without, with_new = forecast(ENROLMENT, 300), forecast(ENROLMENT, 300, 10, new_from=8)
    assert abs(without[:, 8].mean() - with_new[:, 8].mean()) < 1


def test_a_new_hospital_is_not_judged_on_two_weeks():
    slow_start = made_up(*[(c, 2, 40) for c in "abcd"], ("new", 0, 2))
    total = forecast(slow_start, 1000)
    assert np.diff(total.mean(axis=0))[:10].mean() > 8.5  # still expected to recruit, even with nobody so far


def test_a_finished_trial_is_finished():
    assert finish(forecast(ENROLMENT, 100), 100, "2026-12-21") == [pd.Timestamp("2026-12-21")] * 3


def test_countries_already_in_the_trial_are_not_suggested():
    register = pd.read_csv(ROOT / "data/register.csv")
    assert "Spain" not in countries(register, ["Spain"]).index and "Spain" in countries(register, []).index


def test_the_page_opens_and_the_controls_work():
    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60).run()
    assert not app.exception
    before = app.metric[1].value
    app.slider[0].set_value(20).run()
    assert not app.exception and app.metric[1].value != before
    app.number_input[0].set_value(150).run()
    assert not app.exception and app.metric[0].value.endswith("of 150")
