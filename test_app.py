import pytest
from app import parse_array, insertion_sort_steps

# ---------------------- VALID INPUT TESTS ----------------------

def test_simple_lists():
    assert parse_array("1,2,3") == [1, 2, 3]
    assert parse_array("4 5 6") == [4, 5, 6]
    assert parse_array("10") == [10]


def test_duplicates_allowed():
    assert parse_array("5,5,5") == [5, 5, 5]


def test_tuple_formats_valid():
    assert parse_array("(1,2,3)") == [1, 2, 3]


def test_list_formats_valid():
    assert parse_array("[7,8,9]") == [7, 8, 9]


def test_single_element_parentheses():
    assert parse_array("(7)") == [7]


def test_single_element_brackets():
    assert parse_array("[7]") == [7]


def test_maximum_20_elements_passes():
    arr = ",".join(str(i) for i in range(1, 21))
    assert len(parse_array(arr)) == 20


# ---------------------- FAILURE TESTS ----------------------

def test_empty_input_fails():
    with pytest.raises(Exception):
        parse_array("")


def test_non_integer_fails():
    with pytest.raises(Exception):
        parse_array("3, x, 5")


def test_decimal_fails():
    with pytest.raises(Exception):
        parse_array("3, 4.5, 6")


def test_scientific_notation_fails():
    with pytest.raises(Exception):
        parse_array("3, 2e5, 7")


def test_negative_numbers_fail():
    with pytest.raises(Exception):
        parse_array("1, -3, 5")


def test_wrong_delimiter_fails():
    with pytest.raises(Exception):
        parse_array("3:4:5")


def test_more_than_20_fails():
    arr = ",".join(str(i) for i in range(25))
    with pytest.raises(Exception):
        parse_array(arr)


def test_single_letter_fails():
    with pytest.raises(Exception):
        parse_array("k")


def test_consecutive_commas_fail():
    with pytest.raises(Exception):
        parse_array("1,,2,3").  #double consecutive comma


def test_consecutive_spaces_fail():
    with pytest.raises(Exception):
        parse_array("1  2 3")   #double space


def test_trailing_comma_fails():
    with pytest.raises(Exception):
        parse_array("1,2,3,")


def test_unclosed_parenthesis_fails():
    with pytest.raises(Exception):
        parse_array("(1,2,3")


def test_unclosed_bracket_fails():
    with pytest.raises(Exception):
        parse_array("[1,2,3")


def test_mismatched_closing_fails():
    with pytest.raises(Exception):
        parse_array("(1,2,3]")  #brackets arent the same 


# ---------------------- INSERTION SORT TEST ----------------------

def test_insertion_sort_produces_sorted_final_state():
    steps = list(insertion_sort_steps([5, 2, 4, 6, 1, 3]))
    final_state, i, j, desc = steps[-1]
    assert final_state == [1, 2, 3, 4, 5, 6]
    assert "Sorted" in desc