from tdd.string_calculator import StringCalculator


def test_should_return_zero_when_empty_string():
    assert StringCalculator().add("") == 0

def test_should_return_the_value_of_a_single_string():
    assert StringCalculator().add("1") == 1