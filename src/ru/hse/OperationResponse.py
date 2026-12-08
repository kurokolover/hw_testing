import base64

from javaobj import JavaClass, JavaObject, JavaString, dumps, loads


class _BoxedValue(JavaObject):
    def __init__(self, descriptor: JavaClass, value: object) -> None:
        super().__init__()
        self.classdesc = descriptor
        self.value = value


class OperationResponse:
    SUCCEED = 0
    ALREADY_LOGGED = 1
    NOT_LOGGED = 2
    NO_USER_INCORRECT_PASSWORD = 3
    INCORRECT_RESPONSE = 4
    UNDEFINED_ERROR = 5
    INCORRECT_SESSION = 6
    NO_MONEY = 7
    ENCODING_ERROR = 8
    ALREADY_INITIATED = 9
    NULL_ARGUMENT = 10
    CONNECTION_ERROR = 11

    NOT_LOGGED_RESPONSE: "OperationResponse"
    INCORRECT_SESSION_RESPONSE: "OperationResponse"
    CONNECTION_ERROR_RESPONSE: "OperationResponse"

    def __init__(self, code: int, body: object = None) -> None:
        self.code = code
        self.body = body

    def to_result_string(self) -> str:
        if self.body is None:
            return str(self.code)
        if isinstance(self.body, OperationResponse):
            return f"{self.code}|3|{self.body.to_result_string()}"
        if isinstance(self.body, str):
            return f"{self.code}|1|{self.body}"
        return f"{self.code}|2|{self._response_to_string(self.body)}"

    @classmethod
    def from_string(cls, string: str) -> "OperationResponse":
        code_text, separator, remainder = string.partition("|")
        try:
            code = int(code_text)
            if not separator and code >= 0:
                return cls(code)
            mode_text, separator, body = remainder.partition("|")
            if separator:
                return cls._decode_body(code, int(mode_text), body)
        except ValueError:
            return cls(cls.UNDEFINED_ERROR, string)
        return cls(cls.UNDEFINED_ERROR, string)

    @classmethod
    def _decode_body(cls, code: int, mode: int, body: str) -> "OperationResponse":
        if mode == 1:
            return cls(code, body)
        if mode == 2:
            return cls(code, cls._response_from_string(body))
        if mode == 3:
            return cls(code, cls.from_string(body))
        raise ValueError(f"Unknown response mode: {mode}")

    @classmethod
    def code_to_error_message(cls, code: int) -> str:
        messages = {
            cls.SUCCEED: "SUCCEED",
            cls.ALREADY_LOGGED: "ALREADY LOGGED OR REGISTERED",
            cls.NOT_LOGGED: "NOT LOGGED",
            cls.NO_USER_INCORRECT_PASSWORD: "INCORRECT PASSWORD OR NO SUCH USER",
            cls.INCORRECT_RESPONSE: "INCORRECT RESPONCE",
            cls.UNDEFINED_ERROR: "UNDEFINED ERROR",
            cls.INCORRECT_SESSION: "INCORRECT SESSION NUMBER",
            cls.NO_MONEY: "NOT ENOUGH MONEYS ON BALANCE",
            cls.ENCODING_ERROR: "ENCODING CANNOT BE MADE",
            cls.ALREADY_INITIATED: "ACCOUNT WAS ALREADY INITIATED",
            cls.NULL_ARGUMENT: "Null argument is prohibited",
            cls.CONNECTION_ERROR: "No connection to server",
        }
        return messages.get(code, f"CODE_{code}")

    def __str__(self) -> str:
        message = self.code_to_error_message(self.code)
        if self.body is not None:
            return f"{message}[{self.body}]"
        return message

    @staticmethod
    def _response_to_string(value: object) -> str:
        class_specs: dict[type, tuple[str, int, str]] = {
            bool: ("java.lang.Boolean", -3665804199014368530, "Z"),
            int: ("java.lang.Long", 4290774380558885855, "J"),
            float: ("java.lang.Double", -9172774392245257468, "D"),
        }
        spec = class_specs.get(type(value))
        if spec is None:
            raise RuntimeError(f"Unsupported response body: {type(value).__name__}")

        # Java uses these identifiers in ObjectOutputStream class descriptors.
        descriptor = JavaClass()
        descriptor.name, descriptor.serialVersionUID, field_type = spec
        descriptor.flags = 2  # SC_SERIALIZABLE
        descriptor.fields_names = ["value"]
        descriptor.fields_types = [JavaString(field_type)]

        if not isinstance(value, bool):
            number = JavaClass()
            number.name = "java.lang.Number"
            number.serialVersionUID = -8742448824652078965
            number.flags = 2
            descriptor.superclass = number

        try:
            boxed = _BoxedValue(descriptor, value)
            return base64.b64encode(dumps(boxed)).decode("ascii")
        except Exception as exc:
            raise RuntimeError(f"Serialization error: {exc}") from exc

    @staticmethod
    def _response_from_string(string: str) -> int | float:
        try:
            serialized = base64.b64decode(string, validate=True)
            boxed = loads(serialized)
        except Exception as exc:
            raise ValueError("Invalid Java response body") from exc
        value = getattr(boxed, "value", None)
        if isinstance(value, (int, float)):
            return value
        raise ValueError("Java response body must be a boxed number or boolean")


OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(OperationResponse.NOT_LOGGED)
OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(
    OperationResponse.INCORRECT_SESSION
)
OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(
    OperationResponse.CONNECTION_ERROR
)
