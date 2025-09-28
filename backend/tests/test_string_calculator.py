from backend.src.string_calculator import add

def test_empty_string_returns_zero():
    assert add("") == 0

def test_single_number_returns_value():
    assert add("1") == 1
    assert add("42") == 42

def test_two_numbers_comma_separated():
    assert add("1,5") == 6
    assert add("10,20") == 30

def test_unknown_amount_of_numbers():
    assert add("1,2,3,4") == 10
    assert add("5,5,5,5,5") == 25

def test_newline_between_numbers():
    assert add("1\n2,3") == 6
    assert add("4\n5\n6") == 15

def test_custom_single_char_delimiter():
    assert add("//;\n1;2") == 3
    assert add("//|\n2|3|4") == 9

def test_negative_numbers_raise_with_message():
    with pytest.raises(ValueError) as exc:
        add("-1")
    assert str(exc.value) == "negative numbers not allowed -1"

def test_multiple_negative_numbers_message():
    with pytest.raises(ValueError) as exc:
        add("2,-4,3,-5")
    assert str(exc.value) == "negative numbers not allowed -4,-5"
