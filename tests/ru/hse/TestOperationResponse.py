import pytest

from ru.hse.OperationResponse import OperationResponse


@pytest.mark.parametrize("value", [0, -9223372036854775808, 30.5, True])
def test_mode_two_round_trip(value):
    encoded = OperationResponse(OperationResponse.SUCCEED, value).to_result_string()

    decoded = OperationResponse.from_string(encoded)

    assert encoded.startswith("0|2|rO0AB")
    assert decoded.code == OperationResponse.SUCCEED
    assert type(decoded.body) is type(value)
    assert decoded.body == value


def test_nested_message_can_contain_delimiter():
    inner = OperationResponse(OperationResponse.UNDEFINED_ERROR, "invalid|amount")
    original = OperationResponse(OperationResponse.INCORRECT_RESPONSE, inner)

    decoded = OperationResponse.from_string(original.to_result_string())

    assert decoded.code == OperationResponse.INCORRECT_RESPONSE
    assert isinstance(decoded.body, OperationResponse)
    assert decoded.body.code == OperationResponse.UNDEFINED_ERROR
    assert decoded.body.body == "invalid|amount"


@pytest.mark.parametrize("text", ["0|2|invalid", "0|1", "0|42|unknown"])
def test_malformed_response_keeps_original_text(text):
    decoded = OperationResponse.from_string(text)

    assert decoded.code == OperationResponse.UNDEFINED_ERROR
    assert decoded.body == text
