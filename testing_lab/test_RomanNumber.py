from RomanNumber import convert_to_roman


def test_one():
    assert convert_to_roman(1) == "I"


def test_five():
    assert convert_to_roman(5) == "V"


def test_ten():
    assert convert_to_roman(10) == "X"


def test_four():
    assert convert_to_roman(4) == "IV"


def test_nine():
    assert convert_to_roman(9) == "IX"


def test_forty():
    assert convert_to_roman(40) == "XL"


def test_ninety():
    assert convert_to_roman(90) == "XC"


def test_four_hundred():
    assert convert_to_roman(400) == "CD"


def test_nine_hundred():
    assert convert_to_roman(900) == "CM"


def test_forty_nine():
    assert convert_to_roman(49) == "XLIX"


def test_four_hundred_forty_four():
    assert convert_to_roman(444) == "CDXLIV"


def test_two_thousand_twenty_four():
    assert convert_to_roman(2024) == "MMXXIV"


def test_maximum_value():
    assert convert_to_roman(3999) == "MMMCMXCIX"