from string import Template

import pandas as pd
import pytest

from scripts.slide_content import TEMPLATE, values
from scripts.slide_corrector import f1_from_rates

# classes the fake data does not have, so their per-class placeholders stay empty
ABSENT = ("Analysis", "Backdoor", "DoS", "Fuzzers", "Generic", "Reconnaissance", "Shellcode")


def test_every_placeholder_is_filled_from_a_fresh_run(results_dir):
    """Catches a results column the slide script reads but the pipeline no longer writes."""
    filled = values(results_dir)
    wanted = set(Template(TEMPLATE.read_text()).get_identifiers())
    assert {k for k in wanted - filled.keys() if not any(c in k for c in ABSENT)} == set()


def test_f1_from_rates_undoes_the_row_shares():
    rates = pd.DataFrame({"a": [0.5, 0.1], "b": [0.5, 0.9]}, index=["a", "b"])  # counts 2,2 and 1,9
    f1 = f1_from_rates(rates, pd.Series({"b": 10, "a": 4}))
    assert f1.to_dict() == pytest.approx({"a": 4 / 7, "b": 18 / 21})
