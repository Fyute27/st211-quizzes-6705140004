from unittest.mock import Mock

def test_side_effect_list():
    mock = Mock()
    mock.get_data.return_value = ["A", "B", "C"]

    print(mock.get_data())
    print(mock.get_data())
    print(mock.get_data())