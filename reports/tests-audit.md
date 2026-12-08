# Вывод Vulture и Bandit для tests

Дополнительная диагностика выполнялась с полным набором правил. Классификация замечаний приведена в [аналитической части](analysis.md).

## До исправлений

<details>
<summary><code>vulture tests</code> — код 3</summary>

    tests/ru/hse/client/TestServerClientSystem.py:24: unused method 'server_for_tests' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:21: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:26: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:43: unused variable 'encodedIncorrect' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:47: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:76: unused variable 'encodedIncorrect' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:80: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:101: unused variable 'encodedIncorrect' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:105: unused attribute 'side_effect' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:133: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:137: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:138: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:157: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:161: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:162: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:185: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:189: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:190: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:212: unused variable 'manager' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:318: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:324: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:325: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountModuleData.py:38: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountModuleData.py:69: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountModuleData.py:109: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountModuleData.py:136: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountModuleData.py:137: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountModuleData.py:169: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountModuleData.py:218: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountModuleData.py:249: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:23: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:27: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:48: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:52: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:68: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:72: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:73: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:74: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:92: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:96: unused attribute 'side_effect' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:118: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:122: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:123: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:144: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:148: unused attribute 'activeSession' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:165: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:169: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:170: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:190: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:194: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:195: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:214: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:218: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:219: unused attribute 'side_effect' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:22: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:27: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:28: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:44: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:49: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:50: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:51: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:78: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:83: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:84: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:107: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:112: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:113: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:129: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:134: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:135: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:136: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:153: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:159: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:160: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:161: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:184: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:190: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:191: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:192: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:193: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:194: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:223: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:228: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:229: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:253: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:259: unused attribute 'side_effect' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:263: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:264: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:265: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:292: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:293: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:319: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:320: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:321: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:339: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:347: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:348: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:349: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:351: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:371: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:376: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:377: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:378: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:400: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:406: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:407: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:408: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:409: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:410: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:437: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:443: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:444: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:471: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:477: unused attribute 'side_effect' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:481: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:482: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:483: unused attribute 'return_value' (60% confidence)

</details>

<details>
<summary><code>bandit -r tests</code> — код 1</summary>

    [main]  INFO    profile include tests: None
    [main]  INFO    profile exclude tests: None
    [main]  INFO    cli include tests: None
    [main]  INFO    cli exclude tests: None
    [main]  INFO    running on Python 3.12.16
    Run started:2026-12-08 11:48:17.325919+00:00

    Test results:
    >> Issue: [B404:blacklist] Consider possible security implications associated with the subprocess module.
       Severity: Low   Confidence: High
       CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess
       Location: tests/ru/hse/client/TestServerClientSystem.py:5:0
    4   import pytest
    5   from subprocess import Popen, PIPE
    6   from pathlib import Path

    --------------------------------------------------
    >> Issue: [B607:start_process_with_partial_path] Starting a process with a partial executable path
       Severity: Low   Confidence: High
       CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b607_start_process_with_partial_path.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:35:18
    34
    35          process = Popen(
    36              ["java", "-jar", jar_path.name],
    37              cwd=str(server_dir),
    38              stdin=PIPE,
    39              stdout=PIPE,
    40              stderr=PIPE,
    41              text=True,
    42          )
    43

    --------------------------------------------------
    >> Issue: [B603:subprocess_without_shell_equals_true] subprocess call - check for execution of untrusted input.
       Severity: Low   Confidence: High
       CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:35:18
    34
    35          process = Popen(
    36              ["java", "-jar", jar_path.name],
    37              cwd=str(server_dir),
    38              stdin=PIPE,
    39              stdout=PIPE,
    40              stderr=PIPE,
    41              text=True,
    42          )
    43

    --------------------------------------------------
    >> Issue: [B110:try_except_pass] Try, Except, Pass detected.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b110_try_except_pass.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:53:8
    52                  process.stdin.flush()
    53          except Exception:
    54              pass
    55

    --------------------------------------------------
    >> Issue: [B110:try_except_pass] Try, Except, Pass detected.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b110_try_except_pass.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:65:16
    64                      process.kill()
    65                  except Exception:
    66                      pass
    67

    --------------------------------------------------
    >> Issue: [B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes.
       Severity: Low   Confidence: High
       CWE: CWE-330 (https://cwe.mitre.org/data/definitions/330.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_calls.html#b311-random
       Location: tests/ru/hse/client/TestServerClientSystem.py:73:21
    72          #arrange
    73          rand_value = randint(0, 2000)
    74          login = f"loginRegisterCorrect_{rand_value}"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:80:8
    79          #assert
    80          assert account is not None
    81          assert account.active_session

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:81:8
    80          assert account is not None
    81          assert account.active_session
    82

    --------------------------------------------------
    >> Issue: [B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes.
       Severity: Low   Confidence: High
       CWE: CWE-330 (https://cwe.mitre.org/data/definitions/330.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_calls.html#b311-random
       Location: tests/ru/hse/client/TestServerClientSystem.py:87:21
    86          #arrange
    87          rand_value = randint(0, 2000)
    88          login = f"loginCorrectForRelogin_{rand_value}"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:96:8
    95          #assert
    96          assert account is not None
    97          assert account.active_session

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:97:8
    96          assert account is not None
    97          assert account.active_session
    98

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:20:27
    19          correct_login = "user"
    20          correct_password = "somePassword"
    21          encoded_password = AccountManager.get_encoded_password(

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:35:8
    34          #assert
    35          assert account is not None, "Account is null after succeed login"
    36          assert account.active_session == correct_session, "Account session is incorrect"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:36:8
    35          assert account is not None, "Account is null after succeed login"
    36          assert account.active_session == correct_session, "Account session is incorrect"
    37          assert len(account_manager.get_exceptions()) == 0, "Exceptions should be empty after successful login"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:37:8
    36          assert account.active_session == correct_session, "Account session is incorrect"
    37          assert len(account_manager.get_exceptions()) == 0, "Exceptions should be empty after successful login"
    38

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'wrongPassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:42:29
    41          correct_login = "user"
    42          incorrect_password = "wrongPassword"  # Исправлено: должно отличаться от корректного пароля в коде Java (в оригинале оба были somePassword)
    43          encodedIncorrect = AccountManager.get_encoded_password(incorrect_password) if hasattr(AccountManager,

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:62:8
    61          #assert
    62          assert account is None, "Account is not null after login with invalid credentials"
    63          assert len(exceptions) == 1, "AccountManager contains 0 or >1 exceptions after incorrect credentials login"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:63:8
    62          assert account is None, "Account is not null after login with invalid credentials"
    63          assert len(exceptions) == 1, "AccountManager contains 0 or >1 exceptions after incorrect credentials login"
    64

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:67:12
    66              response = exc.response
    67              assert response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD, "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
    68              assert response.body is None, "Response body is not null after incorrect credentials call of login"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:68:12
    67              assert response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD, "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
    68              assert response.body is None, "Response body is not null after incorrect credentials call of login"
    69          else:

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:75:29
    74          correct_login = "user"
    75          incorrect_password = "somePassword"
    76          encodedIncorrect = "mocked_encoded"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:91:8
    90          # Asserts
    91          assert account is None, "Account не должен быть создан при уже существующей авторизации"
    92          assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:92:8
    91          assert account is None, "Account не должен быть создан при уже существующей авторизации"
    92          assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
    93          assert isinstance(exc, OperationException), "Исключение должно быть типа OperationException"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:93:8
    92          assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
    93          assert isinstance(exc, OperationException), "Исключение должно быть типа OperationException"
    94          assert exc.response.body == correct_session, f"Session_id в ответе отличается от {correct_session}"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:94:8
    93          assert isinstance(exc, OperationException), "Исключение должно быть типа OperationException"
    94          assert exc.response.body == correct_session, f"Session_id в ответе отличается от {correct_session}"
    95          assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Неверный код ошибки ALREADY_LOGGED"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:95:8
    94          assert exc.response.body == correct_session, f"Session_id в ответе отличается от {correct_session}"
    95          assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Неверный код ошибки ALREADY_LOGGED"
    96

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:100:29
    99          correct_login = "user"
    100         incorrect_password = "somePassword"
    101         encodedIncorrect = "mocked_encoded"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:119:8
    118         # Asserts аналогичны предыдущему тесту с поправкой на локальный кеш:
    119         assert account is None, "Account is not null after already logged state from local cache for login"
    120         assert len(

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:120:8
    119         assert account is None, "Account is not null after already logged state from local cache for login"
    120         assert len(
    121             exceptions) == 1, "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
    122         assert isinstance(exc,

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:122:8
    121             exceptions) == 1, "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
    122         assert isinstance(exc,
    123                           OperationException), "Response is null after already logged state from local cache for login"
    124         assert exc.response.body == correct_session, "Response body is equal to already logged session after already logged state from local cache for login"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:124:8
    123                           OperationException), "Response is null after already logged state from local cache for login"
    124         assert exc.response.body == correct_session, "Response body is equal to already logged session after already logged state from local cache for login"
    125         assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Response code is not ALREADY LOGGED after already logged state from local cache for login"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:125:8
    124         assert exc.response.body == correct_session, "Response body is equal to already logged session after already logged state from local cache for login"
    125         assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Response code is not ALREADY LOGGED after already logged state from local cache for login"
    126

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:132:27
    131         correct_login = "user"
    132         correct_password = "somePassword"
    133         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:148:8
    147         # assert
    148         assert logout_result is True, "False returned after succeed call of logout on correct state and credentials"
    149         assert len(

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:149:8
    148         assert logout_result is True, "False returned after succeed call of logout on correct state and credentials"
    149         assert len(
    150             account_manager.get_exceptions()) == 0, "Exceptions happens during succeed call of logout on correct state and credentials"
    151

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:156:27
    155         correct_login = "user"
    156         correct_password = "somePassword"
    157         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:173:8
    172         # assert
    173         assert logout_result is False, "Logout result is true for not_logged code from remote server during logout"
    174         assert len(

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:174:8
    173         assert logout_result is False, "Logout result is true for not_logged code from remote server during logout"
    174         assert len(
    175             account_manager.get_exceptions()) == 1, "There are 0 or >1 exceptions for not_logged code from remote server during logout"
    176         assert exc.response is not None, "Response is null for not_logged code from remote server during logout"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:176:8
    175             account_manager.get_exceptions()) == 1, "There are 0 or >1 exceptions for not_logged code from remote server during logout"
    176         assert exc.response is not None, "Response is null for not_logged code from remote server during logout"
    177         assert exc.response.body is None, "Response body is null for NOT LOGGED not_logged code from remote server during logout"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:177:8
    176         assert exc.response is not None, "Response is null for not_logged code from remote server during logout"
    177         assert exc.response.body is None, "Response body is null for NOT LOGGED not_logged code from remote server during logout"
    178         assert exc.response.code == OperationResponse.NOT_LOGGED, "Response code is not NOT LOGGED not_logged code from remote server during logout"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:178:8
    177         assert exc.response.body is None, "Response body is null for NOT LOGGED not_logged code from remote server during logout"
    178         assert exc.response.code == OperationResponse.NOT_LOGGED, "Response code is not NOT LOGGED not_logged code from remote server during logout"
    179

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:184:27
    183         correct_login = "user"
    184         correct_password = "somePassword"
    185         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:202:8
    201         # assert
    202         assert logout_result is False, "Logout result is true for logout call with no account in cache"
    203         assert len(

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:203:8
    202         assert logout_result is False, "Logout result is true for logout call with no account in cache"
    203         assert len(
    204             account_manager.get_exceptions()) == 1, "There are 0 or >1 exceptions for logout call with no account in cache"
    205         assert exc.response is not None, "Response is null for logout call with no account in cache"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:205:8
    204             account_manager.get_exceptions()) == 1, "There are 0 or >1 exceptions for logout call with no account in cache"
    205         assert exc.response is not None, "Response is null for logout call with no account in cache"
    206         assert exc.response.body is None, "Response body is not null for logout call with no account in cache"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:206:8
    205         assert exc.response is not None, "Response is null for logout call with no account in cache"
    206         assert exc.response.body is None, "Response body is not null for logout call with no account in cache"
    207         assert exc.response.code == OperationResponse.NOT_LOGGED, "Response code is not NOT LOGGED for logout call with no account in cache"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:207:8
    206         assert exc.response.body is None, "Response body is not null for logout call with no account in cache"
    207         assert exc.response.code == OperationResponse.NOT_LOGGED, "Response code is not NOT LOGGED for logout call with no account in cache"
    208

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:220:8
    219         exc = excinfo.value
    220         assert exc is not None, "Exception is null after account manager init with first null argument"
    221         assert exc.response is not None, "Exception response is null after account manager init with first null argument"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:221:8
    220         assert exc is not None, "Exception is null after account manager init with first null argument"
    221         assert exc.response is not None, "Exception response is null after account manager init with first null argument"
    222         assert exc.response.code == OperationResponse.NULL_ARGUMENT, \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:222:8
    221         assert exc.response is not None, "Exception response is null after account manager init with first null argument"
    222         assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
    223             "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
    224         assert exc.response.body is None, \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:224:8
    223             "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
    224         assert exc.response.body is None, \
    225             "Exception response body is not null after account manager init with first null argument"
    226

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:235:8
    234         exc = excinfo.value
    235         assert exc is not None, "Exception is null after account manager init with second null argument"
    236         assert exc.response is not None, "Exception response is null after account manager init with second null argument"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:236:8
    235         assert exc is not None, "Exception is null after account manager init with second null argument"
    236         assert exc.response is not None, "Exception response is null after account manager init with second null argument"
    237         assert exc.response.code == OperationResponse.NULL_ARGUMENT, \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:237:8
    236         assert exc.response is not None, "Exception response is null after account manager init with second null argument"
    237         assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
    238             "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
    239         assert exc.response.body is None, \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:239:8
    238             "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
    239         assert exc.response.body is None, \
    240             "Exception response body is not null after account manager init with second null argument"
    241

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:250:8
    249         exc = excinfo.value
    250         assert exc is not None, "Exception is null after account manager init with both null arguments"
    251         assert exc.response is not None, "Exception response is null after account manager init with both null arguments"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:251:8
    250         assert exc is not None, "Exception is null after account manager init with both null arguments"
    251         assert exc.response is not None, "Exception response is null after account manager init with both null arguments"
    252         assert exc.response.code == OperationResponse.NULL_ARGUMENT, \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:252:8
    251         assert exc.response is not None, "Exception response is null after account manager init with both null arguments"
    252         assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
    253             "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
    254         assert exc.response.body is None, \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:254:8
    253             "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
    254         assert exc.response.body is None, \
    255             "Exception response body is not null after account manager init with both null arguments"
    256

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:269:8
    268         # Assert
    269         assert account is None, "Account is not null after login call with first null argument"
    270         assert len(exceptions) == 1, \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:270:8
    269         assert account is None, "Account is not null after login call with first null argument"
    270         assert len(exceptions) == 1, \
    271             "There are 0 or >1 exceptions after login call with first null argument"
    272         assert exc.response is not None, \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:272:8
    271             "There are 0 or >1 exceptions after login call with first null argument"
    272         assert exc.response is not None, \
    273             "Exception response is null after login call with first null argument"
    274         assert exc.response.code == OperationResponse.NULL_ARGUMENT, \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:274:8
    273             "Exception response is null after login call with first null argument"
    274         assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
    275             "Exception response code is not NULL ARGUMENT after login call with first null argument"
    276         assert exc.response.body is None, \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:276:8
    275             "Exception response code is not NULL ARGUMENT after login call with first null argument"
    276         assert exc.response.body is None, \
    277             "Exception response body is not null after login call with first null argument"
    278

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:290:8
    289         # assert
    290         assert account is None, "Account is not null after login call with second null argument"
    291         assert len(exceptions) == 1, "There are 0 or >1 exceptions after login call with second null argument"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:291:8
    290         assert account is None, "Account is not null after login call with second null argument"
    291         assert len(exceptions) == 1, "There are 0 or >1 exceptions after login call with second null argument"
    292         assert exc.response is not None, "Exception response is null after login call with second null argument"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:292:8
    291         assert len(exceptions) == 1, "There are 0 or >1 exceptions after login call with second null argument"
    292         assert exc.response is not None, "Exception response is null after login call with second null argument"
    293         assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after login call with second null argument"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:293:8
    292         assert exc.response is not None, "Exception response is null after login call with second null argument"
    293         assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after login call with second null argument"
    294         assert exc.response.body is None, "Exception response body is not null after login call with second null argument"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:294:8
    293         assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after login call with second null argument"
    294         assert exc.response.body is None, "Exception response body is not null after login call with second null argument"
    295

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:307:8
    306         # assert
    307         assert not logout_result, "Logout result is true after logout call with null argument"
    308         assert len(exceptions) == 1, "There are 0 or >1 exceptions after logout call with null argument"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:308:8
    307         assert not logout_result, "Logout result is true after logout call with null argument"
    308         assert len(exceptions) == 1, "There are 0 or >1 exceptions after logout call with null argument"
    309         assert exc.response is not None, "Exception response is null after logout call with null argument"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:309:8
    308         assert len(exceptions) == 1, "There are 0 or >1 exceptions after logout call with null argument"
    309         assert exc.response is not None, "Exception response is null after logout call with null argument"
    310         assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after logout call with null argument"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:310:8
    309         assert exc.response is not None, "Exception response is null after logout call with null argument"
    310         assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after logout call with null argument"
    311         assert exc.response.body is None, "Exception response body is not null after logout call with null argument"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:311:8
    310         assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after logout call with null argument"
    311         assert exc.response.body is None, "Exception response body is not null after logout call with null argument"
    312

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:317:27
    316         correct_login = "user"
    317         correct_password = "somePassword"
    318         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:338:8
    337         # assert
    338         assert not logout_result, "logout result is true for logout call with server answer INCORRECT SESSION"
    339         assert len(exceptions) == 1, "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:339:8
    338         assert not logout_result, "logout result is true for logout call with server answer INCORRECT SESSION"
    339         assert len(exceptions) == 1, "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
    340         assert exc.response is not None, "Exception response is null for logout call with server answer INCORRECT SESSION"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:340:8
    339         assert len(exceptions) == 1, "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
    340         assert exc.response is not None, "Exception response is null for logout call with server answer INCORRECT SESSION"
    341         assert exc.response.code == OperationResponse.INCORRECT_SESSION, "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:341:8
    340         assert exc.response is not None, "Exception response is null for logout call with server answer INCORRECT SESSION"
    341         assert exc.response.code == OperationResponse.INCORRECT_SESSION, "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
    342         assert exc.response.body is None, "Exception response body is not null for logout call with server answer INCORRECT SESSION"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:342:8
    341         assert exc.response.code == OperationResponse.INCORRECT_SESSION, "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
    342         assert exc.response.body is None, "Exception response body is not null for logout call with server answer INCORRECT SESSION"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:27:8
    26          #assert
    27          assert response is not None, "Deposit function return is null for connection error"
    28          assert response.code == OperationResponse.CONNECTION_ERROR, "Error code incorrect during deposit"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:28:8
    27          assert response is not None, "Deposit function return is null for connection error"
    28          assert response.code == OperationResponse.CONNECTION_ERROR, "Error code incorrect during deposit"
    29          assert response.body is None, "Body should be null for connection error"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:29:8
    28          assert response.code == OperationResponse.CONNECTION_ERROR, "Error code incorrect during deposit"
    29          assert response.body is None, "Body should be null for connection error"
    30

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:49:8
    48          #assert
    49          assert response is not None, "Response is null for correct deposit"
    50          assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct deposit"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:50:8
    49          assert response is not None, "Response is null for correct deposit"
    50          assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct deposit"
    51          assert response.body is not None, "Response data field is null for correct deposit"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:51:8
    50          assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct deposit"
    51          assert response.body is not None, "Response data field is null for correct deposit"
    52          assert isinstance(response.body, float), "Response data field value has incorrect type for correct deposit"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:52:8
    51          assert response.body is not None, "Response data field is null for correct deposit"
    52          assert isinstance(response.body, float), "Response data field value has incorrect type for correct deposit"
    53          assert math.isclose(response.body, delta_correct,

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:53:8
    52          assert isinstance(response.body, float), "Response data field value has incorrect type for correct deposit"
    53          assert math.isclose(response.body, delta_correct,
    54                              rel_tol=1e-3), "Returned balance after correct deposit is not equal to value added by deposit"
    55

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:81:8
    80          code_message = OperationResponse.code_to_error_message(exception_code)
    81          assert response is not None, f"Response is null on deposit with system code({code_message})"
    82          assert response.code == exception_code, f"Response return value is not expected system code for incorrect deposit ({code_message})"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:82:8
    81          assert response is not None, f"Response is null on deposit with system code({code_message})"
    82          assert response.code == exception_code, f"Response return value is not expected system code for incorrect deposit ({code_message})"
    83          assert response.body is None, f"Reponse data field is not null for server code where it needs to be so({code_message})"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:83:8
    82          assert response.code == exception_code, f"Response return value is not expected system code for incorrect deposit ({code_message})"
    83          assert response.body is None, f"Reponse data field is not null for server code where it needs to be so({code_message})"
    84

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:97:8
    96          #assert
    97          assert response is not None, "Response is not null for withdraw on not connected account"
    98          assert response.code == OperationResponse.CONNECTION_ERROR, "Response code is not connection error for not connected account and withdraw call"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:98:8
    97          assert response is not None, "Response is not null for withdraw on not connected account"
    98          assert response.code == OperationResponse.CONNECTION_ERROR, "Response code is not connection error for not connected account and withdraw call"
    99          assert response.body is None, "Response code is not null for withdraw on not connected account"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:99:8
    98          assert response.code == OperationResponse.CONNECTION_ERROR, "Response code is not connection error for not connected account and withdraw call"
    99          assert response.body is None, "Response code is not null for withdraw on not connected account"
    100

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:120:8
    119         # Assert
    120         assert response is not None, "Response is null for too-much call on withdraw"
    121         assert response.code == OperationResponse.NO_MONEY, "Response code is not NO_MONEY for too-much withdraw call"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:121:8
    120         assert response is not None, "Response is null for too-much call on withdraw"
    121         assert response.code == OperationResponse.NO_MONEY, "Response code is not NO_MONEY for too-much withdraw call"
    122         assert math.isclose(response.body, init_balance,

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:122:8
    121         assert response.code == OperationResponse.NO_MONEY, "Response code is not NO_MONEY for too-much withdraw call"
    122         assert math.isclose(response.body, init_balance,
    123                             rel_tol=1e-3), "Response data is not a start balance for NO_MONEY on too-much withdraw"
    124

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:149:8
    148         #assert
    149         assert response is not None, "Response is null for correct withdraw"
    150         assert response.code == OperationResponse.SUCCEED, "Response code is not Succeed for correct withdraw"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:150:8
    149         assert response is not None, "Response is null for correct withdraw"
    150         assert response.code == OperationResponse.SUCCEED, "Response code is not Succeed for correct withdraw"
    151         assert response.body is not None, "Response data is null when it needs to be not-null for correct withdraw"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:151:8
    150         assert response.code == OperationResponse.SUCCEED, "Response code is not Succeed for correct withdraw"
    151         assert response.body is not None, "Response data is null when it needs to be not-null for correct withdraw"
    152         assert isinstance(response.body, float), "Response data type is not Double as expected for correct withdraw"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:152:8
    151         assert response.body is not None, "Response data is null when it needs to be not-null for correct withdraw"
    152         assert isinstance(response.body, float), "Response data type is not Double as expected for correct withdraw"
    153         assert math.isclose(response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=1e-3), \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:153:8
    152         assert isinstance(response.body, float), "Response data type is not Double as expected for correct withdraw"
    153         assert math.isclose(response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=1e-3), \
    154             "Withdraw result is not equal to deposit-withdraw for correct withdraw"
    155

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:180:8
    179         #assert
    180         assert response is not None, (
    181             f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
    182         )
    183         assert response.code == exception_code, (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:183:8
    182         )
    183         assert response.code == exception_code, (
    184             f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
    185         )
    186         assert response.body is None, (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:186:8
    185         )
    186         assert response.body is None, (
    187             f"Withdraw result body not null for server code {OperationResponse.code_to_error_message(exception_code)}"
    188         )
    189

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:201:8
    200         #assert
    201         assert response is not None, (
    202             "Response is null for getBalance on not connected account"
    203         )
    204         assert response.code == OperationResponse.CONNECTION_ERROR, (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:204:8
    203         )
    204         assert response.code == OperationResponse.CONNECTION_ERROR, (
    205             f"Expected CONNECTION_ERROR but got Connection error in getBalance test"
    206         )
    207         assert response.body is None, (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:207:8
    206         )
    207         assert response.body is None, (
    208             "Response data body should be None when no dataSource initialized"
    209         )
    210

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:228:8
    227
    228         assert response is not None, "Response is null for correct getBalance"
    229         assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct getBalance"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:229:8
    228         assert response is not None, "Response is null for correct getBalance"
    229         assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct getBalance"
    230         assert response.body is not None, "Response data is null where it needs to be not null for correct getBalance"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:230:8
    229         assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct getBalance"
    230         assert response.body is not None, "Response data is null where it needs to be not null for correct getBalance"
    231         assert isinstance(response.body, float), "Response data have incorrect type for correct getBalance"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:231:8
    230         assert response.body is not None, "Response data is null where it needs to be not null for correct getBalance"
    231         assert isinstance(response.body, float), "Response data have incorrect type for correct getBalance"
    232         assert math.isclose(response.body, init_balance,

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:232:8
    231         assert isinstance(response.body, float), "Response data have incorrect type for correct getBalance"
    232         assert math.isclose(response.body, init_balance,
    233                             rel_tol=1e-3), "Response data is not equal to balance according to correct getBalance"
    234

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:260:8
    259         #assert
    260         assert response is not None, f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
    261         assert response.code == exception_code, f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:261:8
    260         assert response is not None, f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
    261         assert response.code == exception_code, f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
    262         assert response.body is None, f"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:262:8
    261         assert response.code == exception_code, f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
    262         assert response.body is None, f"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
    263

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:272:8
    271         #assert
    272         assert correct_login == account.get_login(), "account login is not equal to passed throw constructor"

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:22:27
    21          correct_login = "someLogin"
    22          correct_password = "somePassword"
    23          encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:36:8
    35          #assert
    36          assert account is not None, "Account is null after succeed login"
    37          assert account.active_session == session_id, "Active session incorrect after correct login"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:37:8
    36          assert account is not None, "Account is null after succeed login"
    37          assert account.active_session == session_id, "Active session incorrect after correct login"
    38

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:47:27
    46          correct_login = "someLogin"
    47          correct_password = "somePassword"
    48          encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:62:8
    61          #assert
    62          assert excinfo.value.response.code == exception_code, "Exception code is not relevant to server answer"
    63

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:67:27
    66          correct_login = "someLogin"
    67          correct_password = "somePassword"
    68          encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:86:8
    85          #assert
    86          assert a is not None, "Login - logout - login sequence needs to be succeed but it is not"
    87

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:91:27
    90          correct_login = "someLogin"
    91          correct_password = "somePassword"
    92          encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:111:8
    110         exc = excinfo.value
    111         assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Logout failed after succeed local login"
    112

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:117:27
    116         correct_login = "someLogin"
    117         correct_password = "somePassword"
    118         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:136:8
    135         #assert
    136         assert exc is not None, "server returned not logged logout is not resulted by non-empty exeption"
    137         assert exc.response is not None, "server returned not logged logout causes null response"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:137:8
    136         assert exc is not None, "server returned not logged logout is not resulted by non-empty exeption"
    137         assert exc.response is not None, "server returned not logged logout causes null response"
    138         assert exc.response.code == OperationResponse.NOT_LOGGED, "server returned not logged logout causes non NOT LOGGER return code"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:138:8
    137         assert exc.response is not None, "server returned not logged logout causes null response"
    138         assert exc.response.code == OperationResponse.NOT_LOGGED, "server returned not logged logout causes non NOT LOGGER return code"
    139

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:143:27
    142         correct_login = "someLogin"
    143         correct_password = "somePassword"
    144         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:157:8
    156         exc = exc_info.value
    157         assert exc is not None, "not logged logout is not resulted by non-empty exeption"
    158         assert exc.response is not None, "not logged logout causes null response"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:158:8
    157         assert exc is not None, "not logged logout is not resulted by non-empty exeption"
    158         assert exc.response is not None, "not logged logout causes null response"
    159         assert exc.response.code == OperationResponse.NOT_LOGGED, "not logged logout causes non NOT LOGGER return code"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:159:8
    158         assert exc.response is not None, "not logged logout causes null response"
    159         assert exc.response.code == OperationResponse.NOT_LOGGED, "not logged logout causes non NOT LOGGER return code"
    160

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:164:27
    163         correct_login = "someLogin"
    164         correct_password = "somePassword"
    165         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:180:8
    179         # assert
    180         assert result is True, "Logout not succeed but it tends to be so"
    181

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:189:27
    188         correct_login = "someLogin"
    189         correct_password = "somePassword"
    190         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:207:8
    206         exc = exc_info.value
    207         assert exc.response is not None, "Exception responce object is null after incorrect login"
    208         assert exc.response.code == exception_code, "Exception code is not relevant to server answer"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:208:8
    207         assert exc.response is not None, "Exception responce object is null after incorrect login"
    208         assert exc.response.code == exception_code, "Exception code is not relevant to server answer"
    209

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:213:27
    212         correct_login = "someLogin"
    213         correct_password = "somePassword"
    214         encoded_password = AccountManager.get_encoded_password(correct_password)  # Предположим, что метод get_encoded_password имитирован или существует в классе (используется как есть)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:236:8
    235         #assert
    236         assert exc is not None, "second attempt logout is not resulted by non-empty exeption"
    237         assert exc.response is not None, "second attempt logout causes null response"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:237:8
    236         assert exc is not None, "second attempt logout is not resulted by non-empty exeption"
    237         assert exc.response is not None, "second attempt logout causes null response"
    238         assert exc.response.code == OperationResponse.NOT_LOGGED, "second attempt logout causes non NOT LOGGER return code"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:238:8
    237         assert exc.response is not None, "second attempt logout causes null response"
    238         assert exc.response.code == OperationResponse.NOT_LOGGED, "second attempt logout causes non NOT LOGGER return code"

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:21:27
    20          correct_login = "someLogin"
    21          correct_password = "somePassword"
    22          encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:38:8
    37          #assert (сохраняем оригинальный текст)
    38          assert start_balance == ret_balance, "Start balance not equal to expected one"
    39

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:43:27
    42          correct_login = "someLogin"
    43          correct_password = "somePassword"
    44          encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:66:8
    65          #assert (сохраняем оригинальный текст)
    66          assert exc.response is not None, "Exception responce is null during incorrect getBalance"
    67          assert exc.response.code == OperationResponse.NOT_LOGGED, "Exception code is not relevant to server answer during incorrect getBalance"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:67:8
    66          assert exc.response is not None, "Exception responce is null during incorrect getBalance"
    67          assert exc.response.code == OperationResponse.NOT_LOGGED, "Exception code is not relevant to server answer during incorrect getBalance"
    68

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:77:27
    76          correct_login = "someLogin"
    77          correct_password = "somePassword"
    78          encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:100:8
    99              exception_code)  # сохраняем оригинальное имя метода codeToErrorMessage как есть
    100         assert exc.response is not None, f"Exception responce is null during exceptio({error_message}) on getBalance"
    101         assert exc.response.code == exception_code, f"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:101:8
    100         assert exc.response is not None, f"Exception responce is null during exceptio({error_message}) on getBalance"
    101         assert exc.response.code == exception_code, f"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance"
    102

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:106:27
    105         correct_login = "someLogin"
    106         correct_password = "somePassword"
    107         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:123:8
    122         #assert
    123         assert ret_balance == delta_correct_deposit, "returned balance after correct deposit not equal to expected one"
    124

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:128:27
    127         correct_login = "someLogin"
    128         correct_password = "somePassword"
    129         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:147:8
    146         #assert
    147         assert ret_balance == delta_correct_deposit, "getBalance after correct deposit not equal to expected one"
    148

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:152:27
    151         correct_login = "someLogin"
    152         correct_password = "somePassword"
    153         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:176:8
    175         #assert
    176         assert exc.response is not None, "Exception responce is null for exception on incorrect deposit"
    177         assert exc.response.code == OperationResponse.NOT_LOGGED, (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:177:8
    176         assert exc.response is not None, "Exception responce is null for exception on incorrect deposit"
    177         assert exc.response.code == OperationResponse.NOT_LOGGED, (
    178             "Exception code is not relevant to server answer for exception on incorrect deposit")
    179

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:183:27
    182         correct_login = "someLogin"
    183         correct_password = "somePassword"
    184         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:212:8
    211         # assert
    212         assert start_balance == balance_after, "After not logged deposit balance was changed"
    213

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:222:27
    221         correct_login = "someLogin"
    222         correct_password = "somePassword"
    223         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:242:8
    241         # assert
    242         assert exception_code == exc.response.code, "Exception code is not relevant to server answer"
    243

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:252:27
    251         correct_login = "someLogin"
    252         correct_password = "somePassword"
    253         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:281:8
    280         # assert
    281         assert start_balance == balance_after_deposit, "After unsucceed not logged deposit balance was changed"
    282

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:286:27
    285         correct_login = "someLogin"
    286         correct_password = "somePassword"
    287         session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:306:8
    305         # assert
    306         assert exception.response is not None, "Response is null for no-money call of withdraw"
    307         assert exception.response.code == OperationResponse.NO_MONEY, "Return code is not NO MONEY for no-money call of withdraw"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:307:8
    306         assert exception.response is not None, "Response is null for no-money call of withdraw"
    307         assert exception.response.code == OperationResponse.NO_MONEY, "Return code is not NO MONEY for no-money call of withdraw"
    308         assert exception.response.body == initial_balance, "Response body does not contain initial balance for no-money call of withdraw"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:308:8
    307         assert exception.response.code == OperationResponse.NO_MONEY, "Return code is not NO MONEY for no-money call of withdraw"
    308         assert exception.response.body == initial_balance, "Response body does not contain initial balance for no-money call of withdraw"
    309

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:313:27
    312         correct_login = "someLogin"
    313         correct_password = "somePassword"
    314         session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:333:8
    332         # assert
    333         assert actual_balance == deposit_amount - withdraw_amount, "Incorrect balance after successful withdraw"
    334

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:338:27
    337         correct_login = "someLogin"
    338         correct_password = "somePassword"
    339         encoded_password = AccountManager.get_encoded_password(

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:364:8
    363         #assert (сохранён оригинальный assert-текст)
    364         assert ret_balance == (
    365                     delta_deposit - delta_withdraw), "getBalance after correct withdraw not equal to expected one"
    366

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:370:27
    369         correct_login = "someLogin"
    370         correct_password = "somePassword"
    371         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:392:8
    391         #assert
    392         assert exc.response is not None, "Exception responce is null after exception(\"+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+\") for withdraw"
    393         assert exc.response.code == OperationResponse.NOT_LOGGED, \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:393:8
    392         assert exc.response is not None, "Exception responce is null after exception(\"+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+\") for withdraw"
    393         assert exc.response.code == OperationResponse.NOT_LOGGED, \
    394             "Exception code is not relevant to server answer after exception(\"+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+\") for withdraw"
    395

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:399:27
    398         correct_login = "someLogin"
    399         correct_password = "somePassword"
    400         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:426:8
    425         #assert
    426         assert balance_after == start_balance, "After not logged withdraw balance was changed"
    427

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:436:27
    435         correct_login = "someLogin"
    436         correct_password = "somePassword"
    437         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:457:8
    456         # assert
    457         assert exc.response is not None, \
    458             f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
    459         assert exc.response.code == exception_code, \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:459:8
    458             f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
    459         assert exc.response.code == exception_code, \
    460             f"Exception code is not relevant to server answer for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
    461

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:470:27
    469         correct_login = "someLogin"
    470         correct_password = "somePassword"
    471         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:499:8
    498         # assert
    499         assert balance_after_withdraw == start_balance, \
    500             "After not logged withdraw the balance was changed"

    --------------------------------------------------

    Code scanned:
        Total lines of code: 937
        Total lines skipped (#nosec): 0
        Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

    Run metrics:
        Total issues (by severity):
            Undefined: 0
            Low: 182
            Medium: 0
            High: 0
        Total issues (by confidence):
            Undefined: 0
            Low: 0
            Medium: 33
            High: 149
    Files skipped (0):

</details>

## После исправлений

<details>
<summary><code>vulture tests</code> — код 3</summary>

    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:24: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:47: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:91: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:125: unused attribute 'side_effect' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:166: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:169: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:195: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:198: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:234: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:237: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:419: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:422: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountModuleData.py:42: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountModuleData.py:87: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountModuleData.py:139: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountModuleData.py:175: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountModuleData.py:176: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountModuleData.py:218: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountModuleData.py:267: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountModuleData.py:310: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:24: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:55: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:80: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:83: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:86: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:110: unused attribute 'side_effect' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:141: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:144: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:200: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:203: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:231: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:234: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:262: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:265: unused attribute 'side_effect' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:24: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:27: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:51: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:54: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:57: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:99: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:102: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:138: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:141: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:165: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:168: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:171: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:197: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:200: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:203: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:238: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:241: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:244: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:247: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:250: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:290: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:293: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:328: unused attribute 'side_effect' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:332: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:333: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:336: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:367: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:370: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:403: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:406: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:409: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:436: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:439: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:442: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:445: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:471: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:474: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:477: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:510: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:513: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:516: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:519: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:522: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:561: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:564: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:602: unused attribute 'side_effect' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:606: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:609: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:610: unused attribute 'return_value' (60% confidence)

</details>

<details>
<summary><code>bandit -r tests</code> — код 1</summary>

    [main]  INFO    profile include tests: None
    [main]  INFO    profile exclude tests: None
    [main]  INFO    cli include tests: None
    [main]  INFO    cli exclude tests: None
    [main]  INFO    running on Python 3.12.16
    Run started:2026-12-08 12:00:54.299263+00:00

    Test results:
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/TestOperationResponse.py:12:4
    11
    12      assert encoded.startswith("0|2|rO0AB")
    13      assert decoded.code == OperationResponse.SUCCEED

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/TestOperationResponse.py:13:4
    12      assert encoded.startswith("0|2|rO0AB")
    13      assert decoded.code == OperationResponse.SUCCEED
    14      assert type(decoded.body) is type(value)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/TestOperationResponse.py:14:4
    13      assert decoded.code == OperationResponse.SUCCEED
    14      assert type(decoded.body) is type(value)
    15      assert decoded.body == value

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/TestOperationResponse.py:15:4
    14      assert type(decoded.body) is type(value)
    15      assert decoded.body == value
    16

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/TestOperationResponse.py:24:4
    23
    24      assert decoded.code == OperationResponse.INCORRECT_RESPONSE
    25      assert isinstance(decoded.body, OperationResponse)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/TestOperationResponse.py:25:4
    24      assert decoded.code == OperationResponse.INCORRECT_RESPONSE
    25      assert isinstance(decoded.body, OperationResponse)
    26      assert decoded.body.code == OperationResponse.UNDEFINED_ERROR

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/TestOperationResponse.py:26:4
    25      assert isinstance(decoded.body, OperationResponse)
    26      assert decoded.body.code == OperationResponse.UNDEFINED_ERROR
    27      assert decoded.body.body == "invalid|amount"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/TestOperationResponse.py:27:4
    26      assert decoded.body.code == OperationResponse.UNDEFINED_ERROR
    27      assert decoded.body.body == "invalid|amount"
    28

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/TestOperationResponse.py:34:4
    33
    34      assert decoded.code == OperationResponse.UNDEFINED_ERROR
    35      assert decoded.body == text

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/TestOperationResponse.py:35:4
    34      assert decoded.code == OperationResponse.UNDEFINED_ERROR
    35      assert decoded.body == text

    --------------------------------------------------
    >> Issue: [B404:blacklist] Consider possible security implications associated with the subprocess module.
       Severity: Low   Confidence: High
       CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess
       Location: tests/ru/hse/client/TestServerClientSystem.py:6:0
    5   from shutil import which
    6   from subprocess import PIPE, STDOUT, Popen, TimeoutExpired
    7   from uuid import uuid4

    --------------------------------------------------
    >> Issue: [B603:subprocess_without_shell_equals_true] subprocess call - check for execution of untrusted input.
       Severity: Low   Confidence: High
       CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:42:18
    41      with log_path.open("w", encoding="utf-8") as log:
    42          process = Popen(
    43              [java, "-jar", str(jar_path), "0"],
    44              cwd=work_dir,
    45              stdin=PIPE,
    46              stdout=log,
    47              stderr=STDOUT,
    48              text=True,
    49          )
    50          try:

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:67:8
    66
    67          assert account is not None
    68          assert account.active_session is not None

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:68:8
    67          assert account is not None
    68          assert account.active_session is not None
    69

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:80:8
    79
    80          assert account is not None
    81          assert account.active_session is not None

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:81:8
    80          assert account is not None
    81          assert account.active_session is not None
    82

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:89:8
    88          account = client.register(login, "somePassword")
    89          assert account is not None
    90

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:92:12
    91          try:
    92              assert client.deposit(account, 30.5) == 30.5
    93              assert client.withdraw(account, 10.0) == 20.5

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:93:12
    92              assert client.deposit(account, 30.5) == 30.5
    93              assert client.withdraw(account, 10.0) == 20.5
    94              assert client.get_balance(account) == 20.5

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:94:12
    93              assert client.withdraw(account, 10.0) == 20.5
    94              assert client.get_balance(account) == 20.5
    95          finally:

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:20:27
    19          correct_login = "user"
    20          correct_password = "somePassword"
    21          correct_session = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:35:8
    34          # assert
    35          assert account is not None, "Account is null after succeed login"
    36          assert account.active_session == correct_session, "Account session is incorrect"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:36:8
    35          assert account is not None, "Account is null after succeed login"
    36          assert account.active_session == correct_session, "Account session is incorrect"
    37          assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:37:8
    36          assert account.active_session == correct_session, "Account session is incorrect"
    37          assert (
    38              len(account_manager.get_exceptions()) == 0
    39          ), "Exceptions should be empty after successful login"
    40

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'wrongPassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:44:29
    43          correct_login = "user"
    44          incorrect_password = "wrongPassword"  # Исправлено: должно отличаться от корректного пароля в коде Java (в оригинале оба были somePassword)
    45

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:64:8
    63          # assert
    64          assert (
    65              account is None
    66          ), "Account is not null after login with invalid credentials"
    67          assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:67:8
    66          ), "Account is not null after login with invalid credentials"
    67          assert (
    68              len(exceptions) == 1
    69          ), "AccountManager contains 0 or >1 exceptions after incorrect credentials login"
    70

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:73:12
    72              response = exc.response
    73              assert (
    74                  response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD
    75              ), "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
    76              assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:76:12
    75              ), "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
    76              assert (
    77                  response.body is None
    78              ), "Response body is not null after incorrect credentials call of login"
    79          else:

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:87:29
    86          correct_login = "user"
    87          incorrect_password = "somePassword"
    88          correct_session = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:104:8
    103         # Asserts
    104         assert (
    105             account is None
    106         ), "Account не должен быть создан при уже существующей авторизации"
    107         assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:107:8
    106         ), "Account не должен быть создан при уже существующей авторизации"
    107         assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
    108         assert isinstance(

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:108:8
    107         assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
    108         assert isinstance(
    109             exc, OperationException
    110         ), "Исключение должно быть типа OperationException"
    111         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:111:8
    110         ), "Исключение должно быть типа OperationException"
    111         assert (
    112             exc.response.body == correct_session
    113         ), f"Session_id в ответе отличается от {correct_session}"
    114         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:114:8
    113         ), f"Session_id в ответе отличается от {correct_session}"
    114         assert (
    115             exc.response.code == OperationResponse.ALREADY_LOGGED
    116         ), "Неверный код ошибки ALREADY_LOGGED"
    117

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:121:29
    120         correct_login = "user"
    121         incorrect_password = "somePassword"
    122         correct_session = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:142:8
    141         # Asserts аналогичны предыдущему тесту с поправкой на локальный кеш:
    142         assert (
    143             account is None
    144         ), "Account is not null after already logged state from local cache for login"
    145         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:145:8
    144         ), "Account is not null after already logged state from local cache for login"
    145         assert (
    146             len(exceptions) == 1
    147         ), "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
    148         assert isinstance(

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:148:8
    147         ), "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
    148         assert isinstance(
    149             exc, OperationException
    150         ), "Response is null after already logged state from local cache for login"
    151         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:151:8
    150         ), "Response is null after already logged state from local cache for login"
    151         assert (
    152             exc.response.body == correct_session
    153         ), "Response body is equal to already logged session after already logged state from local cache for login"
    154         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:154:8
    153         ), "Response body is equal to already logged session after already logged state from local cache for login"
    154         assert (
    155             exc.response.code == OperationResponse.ALREADY_LOGGED
    156         ), "Response code is not ALREADY LOGGED after already logged state from local cache for login"
    157

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:162:27
    161         correct_login = "user"
    162         correct_password = "somePassword"
    163         correct_session = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:181:8
    180         # assert
    181         assert (
    182             logout_result is True
    183         ), "False returned after succeed call of logout on correct state and credentials"
    184         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:184:8
    183         ), "False returned after succeed call of logout on correct state and credentials"
    184         assert (
    185             len(account_manager.get_exceptions()) == 0
    186         ), "Exceptions happens during succeed call of logout on correct state and credentials"
    187

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:191:27
    190         correct_login = "user"
    191         correct_password = "somePassword"
    192         correct_session = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:211:8
    210         # assert
    211         assert (
    212             logout_result is False
    213         ), "Logout result is true for not_logged code from remote server during logout"
    214         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:214:8
    213         ), "Logout result is true for not_logged code from remote server during logout"
    214         assert (
    215             len(account_manager.get_exceptions()) == 1
    216         ), "There are 0 or >1 exceptions for not_logged code from remote server during logout"
    217         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:217:8
    216         ), "There are 0 or >1 exceptions for not_logged code from remote server during logout"
    217         assert (
    218             exc.response is not None
    219         ), "Response is null for not_logged code from remote server during logout"
    220         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:220:8
    219         ), "Response is null for not_logged code from remote server during logout"
    220         assert (
    221             exc.response.body is None
    222         ), "Response body is null for NOT LOGGED not_logged code from remote server during logout"
    223         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:223:8
    222         ), "Response body is null for NOT LOGGED not_logged code from remote server during logout"
    223         assert (
    224             exc.response.code == OperationResponse.NOT_LOGGED
    225         ), "Response code is not NOT LOGGED not_logged code from remote server during logout"
    226

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:230:27
    229         correct_login = "user"
    230         correct_password = "somePassword"
    231         correct_session = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:251:8
    250         # assert
    251         assert (
    252             logout_result is False
    253         ), "Logout result is true for logout call with no account in cache"
    254         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:254:8
    253         ), "Logout result is true for logout call with no account in cache"
    254         assert (
    255             len(account_manager.get_exceptions()) == 1
    256         ), "There are 0 or >1 exceptions for logout call with no account in cache"
    257         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:257:8
    256         ), "There are 0 or >1 exceptions for logout call with no account in cache"
    257         assert (
    258             exc.response is not None
    259         ), "Response is null for logout call with no account in cache"
    260         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:260:8
    259         ), "Response is null for logout call with no account in cache"
    260         assert (
    261             exc.response.body is None
    262         ), "Response body is not null for logout call with no account in cache"
    263         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:263:8
    262         ), "Response body is not null for logout call with no account in cache"
    263         assert (
    264             exc.response.code == OperationResponse.NOT_LOGGED
    265         ), "Response code is not NOT LOGGED for logout call with no account in cache"
    266

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:276:8
    275         exc = excinfo.value
    276         assert (
    277             exc is not None
    278         ), "Exception is null after account manager init with first null argument"
    279         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:279:8
    278         ), "Exception is null after account manager init with first null argument"
    279         assert (
    280             exc.response is not None
    281         ), "Exception response is null after account manager init with first null argument"
    282         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:282:8
    281         ), "Exception response is null after account manager init with first null argument"
    282         assert (
    283             exc.response.code == OperationResponse.NULL_ARGUMENT
    284         ), "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
    285         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:285:8
    284         ), "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
    285         assert (
    286             exc.response.body is None
    287         ), "Exception response body is not null after account manager init with first null argument"
    288

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:296:8
    295         exc = excinfo.value
    296         assert (
    297             exc is not None
    298         ), "Exception is null after account manager init with second null argument"
    299         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:299:8
    298         ), "Exception is null after account manager init with second null argument"
    299         assert (
    300             exc.response is not None
    301         ), "Exception response is null after account manager init with second null argument"
    302         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:302:8
    301         ), "Exception response is null after account manager init with second null argument"
    302         assert (
    303             exc.response.code == OperationResponse.NULL_ARGUMENT
    304         ), "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
    305         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:305:8
    304         ), "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
    305         assert (
    306             exc.response.body is None
    307         ), "Exception response body is not null after account manager init with second null argument"
    308

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:316:8
    315         exc = excinfo.value
    316         assert (
    317             exc is not None
    318         ), "Exception is null after account manager init with both null arguments"
    319         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:319:8
    318         ), "Exception is null after account manager init with both null arguments"
    319         assert (
    320             exc.response is not None
    321         ), "Exception response is null after account manager init with both null arguments"
    322         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:322:8
    321         ), "Exception response is null after account manager init with both null arguments"
    322         assert (
    323             exc.response.code == OperationResponse.NULL_ARGUMENT
    324         ), "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
    325         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:325:8
    324         ), "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
    325         assert (
    326             exc.response.body is None
    327         ), "Exception response body is not null after account manager init with both null arguments"
    328

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:342:8
    341         # Assert
    342         assert (
    343             account is None
    344         ), "Account is not null after login call with first null argument"
    345         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:345:8
    344         ), "Account is not null after login call with first null argument"
    345         assert (
    346             len(exceptions) == 1
    347         ), "There are 0 or >1 exceptions after login call with first null argument"
    348         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:348:8
    347         ), "There are 0 or >1 exceptions after login call with first null argument"
    348         assert (
    349             exc.response is not None
    350         ), "Exception response is null after login call with first null argument"
    351         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:351:8
    350         ), "Exception response is null after login call with first null argument"
    351         assert (
    352             exc.response.code == OperationResponse.NULL_ARGUMENT
    353         ), "Exception response code is not NULL ARGUMENT after login call with first null argument"
    354         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:354:8
    353         ), "Exception response code is not NULL ARGUMENT after login call with first null argument"
    354         assert (
    355             exc.response.body is None
    356         ), "Exception response body is not null after login call with first null argument"
    357

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:368:8
    367         # assert
    368         assert (
    369             account is None
    370         ), "Account is not null after login call with second null argument"
    371         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:371:8
    370         ), "Account is not null after login call with second null argument"
    371         assert (
    372             len(exceptions) == 1
    373         ), "There are 0 or >1 exceptions after login call with second null argument"
    374         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:374:8
    373         ), "There are 0 or >1 exceptions after login call with second null argument"
    374         assert (
    375             exc.response is not None
    376         ), "Exception response is null after login call with second null argument"
    377         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:377:8
    376         ), "Exception response is null after login call with second null argument"
    377         assert (
    378             exc.response.code == OperationResponse.NULL_ARGUMENT
    379         ), "Exception response code is not NULL ARGUMENT after login call with second null argument"
    380         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:380:8
    379         ), "Exception response code is not NULL ARGUMENT after login call with second null argument"
    380         assert (
    381             exc.response.body is None
    382         ), "Exception response body is not null after login call with second null argument"
    383

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:394:8
    393         # assert
    394         assert (
    395             not logout_result
    396         ), "Logout result is true after logout call with null argument"
    397         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:397:8
    396         ), "Logout result is true after logout call with null argument"
    397         assert (
    398             len(exceptions) == 1
    399         ), "There are 0 or >1 exceptions after logout call with null argument"
    400         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:400:8
    399         ), "There are 0 or >1 exceptions after logout call with null argument"
    400         assert (
    401             exc.response is not None
    402         ), "Exception response is null after logout call with null argument"
    403         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:403:8
    402         ), "Exception response is null after logout call with null argument"
    403         assert (
    404             exc.response.code == OperationResponse.NULL_ARGUMENT
    405         ), "Exception response code is not NULL ARGUMENT after logout call with null argument"
    406         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:406:8
    405         ), "Exception response code is not NULL ARGUMENT after logout call with null argument"
    406         assert (
    407             exc.response.body is None
    408         ), "Exception response body is not null after logout call with null argument"
    409

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:413:27
    412         correct_login = "user"
    413         correct_password = "somePassword"
    414         correct_session = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:437:8
    436         # assert
    437         assert (
    438             not logout_result
    439         ), "logout result is true for logout call with server answer INCORRECT SESSION"
    440         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:440:8
    439         ), "logout result is true for logout call with server answer INCORRECT SESSION"
    440         assert (
    441             len(exceptions) == 1
    442         ), "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
    443         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:443:8
    442         ), "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
    443         assert (
    444             exc.response is not None
    445         ), "Exception response is null for logout call with server answer INCORRECT SESSION"
    446         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:446:8
    445         ), "Exception response is null for logout call with server answer INCORRECT SESSION"
    446         assert (
    447             exc.response.code == OperationResponse.INCORRECT_SESSION
    448         ), "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
    449         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:449:8
    448         ), "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
    449         assert (
    450             exc.response.body is None
    451         ), "Exception response body is not null for logout call with server answer INCORRECT SESSION"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:27:8
    26          # assert
    27          assert (
    28              response is not None
    29          ), "Deposit function return is null for connection error"
    30          assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:30:8
    29          ), "Deposit function return is null for connection error"
    30          assert (
    31              response.code == OperationResponse.CONNECTION_ERROR
    32          ), "Error code incorrect during deposit"
    33          assert response.body is None, "Body should be null for connection error"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:33:8
    32          ), "Error code incorrect during deposit"
    33          assert response.body is None, "Body should be null for connection error"
    34

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:57:8
    56          # assert
    57          assert response is not None, "Response is null for correct deposit"
    58          assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:58:8
    57          assert response is not None, "Response is null for correct deposit"
    58          assert (
    59              response.code == OperationResponse.SUCCEED
    60          ), "Response code is not succeed for correct deposit"
    61          assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:61:8
    60          ), "Response code is not succeed for correct deposit"
    61          assert (
    62              response.body is not None
    63          ), "Response data field is null for correct deposit"
    64          assert isinstance(

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:64:8
    63          ), "Response data field is null for correct deposit"
    64          assert isinstance(
    65              response.body, float
    66          ), "Response data field value has incorrect type for correct deposit"
    67          assert math.isclose(

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:67:8
    66          ), "Response data field value has incorrect type for correct deposit"
    67          assert math.isclose(
    68              response.body, delta_correct, rel_tol=1e-3
    69          ), "Returned balance after correct deposit is not equal to value added by deposit"
    70

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:99:8
    98          code_message = OperationResponse.code_to_error_message(exception_code)
    99          assert (
    100             response is not None
    101         ), f"Response is null on deposit with system code({code_message})"
    102         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:102:8
    101         ), f"Response is null on deposit with system code({code_message})"
    102         assert (
    103             response.code == exception_code
    104         ), f"Response return value is not expected system code for incorrect deposit ({code_message})"
    105         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:105:8
    104         ), f"Response return value is not expected system code for incorrect deposit ({code_message})"
    105         assert (
    106             response.body is None
    107         ), f"Reponse data field is not null for server code where it needs to be so({code_message})"
    108

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:121:8
    120         # assert
    121         assert (
    122             response is not None
    123         ), "Response is not null for withdraw on not connected account"
    124         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:124:8
    123         ), "Response is not null for withdraw on not connected account"
    124         assert (
    125             response.code == OperationResponse.CONNECTION_ERROR
    126         ), "Response code is not connection error for not connected account and withdraw call"
    127         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:127:8
    126         ), "Response code is not connection error for not connected account and withdraw call"
    127         assert (
    128             response.body is None
    129         ), "Response code is not null for withdraw on not connected account"
    130

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:152:8
    151         # Assert
    152         assert response is not None, "Response is null for too-much call on withdraw"
    153         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:153:8
    152         assert response is not None, "Response is null for too-much call on withdraw"
    153         assert (
    154             response.code == OperationResponse.NO_MONEY
    155         ), "Response code is not NO_MONEY for too-much withdraw call"
    156         assert math.isclose(

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:156:8
    155         ), "Response code is not NO_MONEY for too-much withdraw call"
    156         assert math.isclose(
    157             response.body, init_balance, rel_tol=1e-3
    158         ), "Response data is not a start balance for NO_MONEY on too-much withdraw"
    159

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:188:8
    187         # assert
    188         assert response is not None, "Response is null for correct withdraw"
    189         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:189:8
    188         assert response is not None, "Response is null for correct withdraw"
    189         assert (
    190             response.code == OperationResponse.SUCCEED
    191         ), "Response code is not Succeed for correct withdraw"
    192         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:192:8
    191         ), "Response code is not Succeed for correct withdraw"
    192         assert (
    193             response.body is not None
    194         ), "Response data is null when it needs to be not-null for correct withdraw"
    195         assert isinstance(

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:195:8
    194         ), "Response data is null when it needs to be not-null for correct withdraw"
    195         assert isinstance(
    196             response.body, float
    197         ), "Response data type is not Double as expected for correct withdraw"
    198         assert math.isclose(

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:198:8
    197         ), "Response data type is not Double as expected for correct withdraw"
    198         assert math.isclose(
    199             response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=1e-3
    200         ), "Withdraw result is not equal to deposit-withdraw for correct withdraw"
    201

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:229:8
    228         # assert
    229         assert (
    230             response is not None
    231         ), f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
    232         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:232:8
    231         ), f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
    232         assert (
    233             response.code == exception_code
    234         ), f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
    235         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:235:8
    234         ), f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
    235         assert (
    236             response.body is None
    237         ), f"Withdraw result body not null for server code {OperationResponse.code_to_error_message(exception_code)}"
    238

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:250:8
    249         # assert
    250         assert (
    251             response is not None
    252         ), "Response is null for getBalance on not connected account"
    253         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:253:8
    252         ), "Response is null for getBalance on not connected account"
    253         assert (
    254             response.code == OperationResponse.CONNECTION_ERROR
    255         ), f"Expected CONNECTION_ERROR but got Connection error in getBalance test"
    256         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:256:8
    255         ), f"Expected CONNECTION_ERROR but got Connection error in getBalance test"
    256         assert (
    257             response.body is None
    258         ), "Response data body should be None when no dataSource initialized"
    259

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:279:8
    278
    279         assert response is not None, "Response is null for correct getBalance"
    280         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:280:8
    279         assert response is not None, "Response is null for correct getBalance"
    280         assert (
    281             response.code == OperationResponse.SUCCEED
    282         ), "Response code is not succeed for correct getBalance"
    283         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:283:8
    282         ), "Response code is not succeed for correct getBalance"
    283         assert (
    284             response.body is not None
    285         ), "Response data is null where it needs to be not null for correct getBalance"
    286         assert isinstance(

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:286:8
    285         ), "Response data is null where it needs to be not null for correct getBalance"
    286         assert isinstance(
    287             response.body, float
    288         ), "Response data have incorrect type for correct getBalance"
    289         assert math.isclose(

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:289:8
    288         ), "Response data have incorrect type for correct getBalance"
    289         assert math.isclose(
    290             response.body, init_balance, rel_tol=1e-3
    291         ), "Response data is not equal to balance according to correct getBalance"
    292

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:321:8
    320         # assert
    321         assert (
    322             response is not None
    323         ), f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
    324         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:324:8
    323         ), f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
    324         assert (
    325             response.code == exception_code
    326         ), f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
    327         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:327:8
    326         ), f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
    327         assert (
    328             response.body is None
    329         ), f"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
    330

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:339:8
    338         # assert
    339         assert (
    340             correct_login == account.get_login()
    341         ), "account login is not equal to passed throw constructor"

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:20:27
    19          correct_login = "someLogin"
    20          correct_password = "somePassword"
    21          session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:35:8
    34          # assert
    35          assert account is not None, "Account is null after succeed login"
    36          assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:36:8
    35          assert account is not None, "Account is null after succeed login"
    36          assert (
    37              account.active_session == session_id
    38          ), "Active session incorrect after correct login"
    39

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:51:27
    50          correct_login = "someLogin"
    51          correct_password = "somePassword"
    52          session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:69:8
    68          # assert
    69          assert (
    70              excinfo.value.response.code == exception_code
    71          ), "Exception code is not relevant to server answer"
    72

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:76:27
    75          correct_login = "someLogin"
    76          correct_password = "somePassword"
    77          session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:99:8
    98          # assert
    99          assert (
    100             a is not None
    101         ), "Login - logout - login sequence needs to be succeed but it is not"
    102

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:106:27
    105         correct_login = "someLogin"
    106         correct_password = "somePassword"
    107         session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:129:8
    128         exc = excinfo.value
    129         assert (
    130             exc.response.code == OperationResponse.ALREADY_LOGGED
    131         ), "Logout failed after succeed local login"
    132

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:137:27
    136         correct_login = "someLogin"
    137         correct_password = "somePassword"
    138         session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:159:8
    158         # assert
    159         assert (
    160             exc is not None
    161         ), "server returned not logged logout is not resulted by non-empty exeption"
    162         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:162:8
    161         ), "server returned not logged logout is not resulted by non-empty exeption"
    162         assert (
    163             exc.response is not None
    164         ), "server returned not logged logout causes null response"
    165         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:165:8
    164         ), "server returned not logged logout causes null response"
    165         assert (
    166             exc.response.code == OperationResponse.NOT_LOGGED
    167         ), "server returned not logged logout causes non NOT LOGGER return code"
    168

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:172:27
    171         correct_login = "someLogin"
    172         correct_password = "somePassword"
    173         session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:185:8
    184         exc = exc_info.value
    185         assert (
    186             exc is not None
    187         ), "not logged logout is not resulted by non-empty exeption"
    188         assert exc.response is not None, "not logged logout causes null response"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:188:8
    187         ), "not logged logout is not resulted by non-empty exeption"
    188         assert exc.response is not None, "not logged logout causes null response"
    189         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:189:8
    188         assert exc.response is not None, "not logged logout causes null response"
    189         assert (
    190             exc.response.code == OperationResponse.NOT_LOGGED
    191         ), "not logged logout causes non NOT LOGGER return code"
    192

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:196:27
    195         correct_login = "someLogin"
    196         correct_password = "somePassword"
    197         session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:215:8
    214         # assert
    215         assert result is True, "Logout not succeed but it tends to be so"
    216

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:227:27
    226         correct_login = "someLogin"
    227         correct_password = "somePassword"
    228         session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:248:8
    247         exc = exc_info.value
    248         assert (
    249             exc.response is not None
    250         ), "Exception responce object is null after incorrect login"
    251         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:251:8
    250         ), "Exception responce object is null after incorrect login"
    251         assert (
    252             exc.response.code == exception_code
    253         ), "Exception code is not relevant to server answer"
    254

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:258:27
    257         correct_login = "someLogin"
    258         correct_password = "somePassword"
    259         session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:282:8
    281         # assert
    282         assert (
    283             exc is not None
    284         ), "second attempt logout is not resulted by non-empty exeption"
    285         assert exc.response is not None, "second attempt logout causes null response"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:285:8
    284         ), "second attempt logout is not resulted by non-empty exeption"
    285         assert exc.response is not None, "second attempt logout causes null response"
    286         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:286:8
    285         assert exc.response is not None, "second attempt logout causes null response"
    286         assert (
    287             exc.response.code == OperationResponse.NOT_LOGGED
    288         ), "second attempt logout causes non NOT LOGGER return code"

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:19:27
    18          correct_login = "someLogin"
    19          correct_password = "somePassword"
    20          session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:41:8
    40          # assert (сохраняем оригинальный текст)
    41          assert start_balance == ret_balance, "Start balance not equal to expected one"
    42

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:46:27
    45          correct_login = "someLogin"
    46          correct_password = "somePassword"
    47          session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:76:8
    75          # assert (сохраняем оригинальный текст)
    76          assert (
    77              exc.response is not None
    78          ), "Exception responce is null during incorrect getBalance"
    79          assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:79:8
    78          ), "Exception responce is null during incorrect getBalance"
    79          assert (
    80              exc.response.code == OperationResponse.NOT_LOGGED
    81          ), "Exception code is not relevant to server answer during incorrect getBalance"
    82

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:94:27
    93          correct_login = "someLogin"
    94          correct_password = "somePassword"
    95          session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:123:8
    122         )  # сохраняем оригинальное имя метода codeToErrorMessage как есть
    123         assert (
    124             exc.response is not None
    125         ), f"Exception responce is null during exceptio({error_message}) on getBalance"
    126         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:126:8
    125         ), f"Exception responce is null during exceptio({error_message}) on getBalance"
    126         assert (
    127             exc.response.code == exception_code
    128         ), f"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance"
    129

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:133:27
    132         correct_login = "someLogin"
    133         correct_password = "somePassword"
    134         session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:153:8
    152         # assert
    153         assert (
    154             ret_balance == delta_correct_deposit
    155         ), "returned balance after correct deposit not equal to expected one"
    156

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:160:27
    159         correct_login = "someLogin"
    160         correct_password = "somePassword"
    161         session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:184:8
    183         # assert
    184         assert (
    185             ret_balance == delta_correct_deposit
    186         ), "getBalance after correct deposit not equal to expected one"
    187

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:191:27
    190         correct_login = "someLogin"
    191         correct_password = "somePassword"
    192         session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:222:8
    221         # assert
    222         assert (
    223             exc.response is not None
    224         ), "Exception responce is null for exception on incorrect deposit"
    225         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:225:8
    224         ), "Exception responce is null for exception on incorrect deposit"
    225         assert (
    226             exc.response.code == OperationResponse.NOT_LOGGED
    227         ), "Exception code is not relevant to server answer for exception on incorrect deposit"
    228

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:232:27
    231         correct_login = "someLogin"
    232         correct_password = "somePassword"
    233         session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:270:8
    269         # assert
    270         assert (
    271             start_balance == balance_after
    272         ), "After not logged deposit balance was changed"
    273

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:285:27
    284         correct_login = "someLogin"
    285         correct_password = "somePassword"
    286         session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:307:8
    306         # assert
    307         assert (
    308             exception_code == exc.response.code
    309         ), "Exception code is not relevant to server answer"
    310

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:322:27
    321         correct_login = "someLogin"
    322         correct_password = "somePassword"
    323         session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:354:8
    353         # assert
    354         assert (
    355             start_balance == balance_after_deposit
    356         ), "After unsucceed not logged deposit balance was changed"
    357

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:361:27
    360         correct_login = "someLogin"
    361         correct_password = "somePassword"
    362         session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:384:8
    383         # assert
    384         assert (
    385             exception.response is not None
    386         ), "Response is null for no-money call of withdraw"
    387         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:387:8
    386         ), "Response is null for no-money call of withdraw"
    387         assert (
    388             exception.response.code == OperationResponse.NO_MONEY
    389         ), "Return code is not NO MONEY for no-money call of withdraw"
    390         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:390:8
    389         ), "Return code is not NO MONEY for no-money call of withdraw"
    390         assert (
    391             exception.response.body == initial_balance
    392         ), "Response body does not contain initial balance for no-money call of withdraw"
    393

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:397:27
    396         correct_login = "someLogin"
    397         correct_password = "somePassword"
    398         session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:422:8
    421         # assert
    422         assert (
    423             actual_balance == deposit_amount - withdraw_amount
    424         ), "Incorrect balance after successful withdraw"
    425

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:429:27
    428         correct_login = "someLogin"
    429         correct_password = "somePassword"
    430         session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:459:8
    458         # assert (сохранён оригинальный assert-текст)
    459         assert ret_balance == (
    460             delta_deposit - delta_withdraw
    461         ), "getBalance after correct withdraw not equal to expected one"
    462

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:466:27
    465         correct_login = "someLogin"
    466         correct_password = "somePassword"
    467         session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:494:8
    493         # assert
    494         assert (
    495             exc.response is not None
    496         ), 'Exception responce is null after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
    497         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:497:8
    496         ), 'Exception responce is null after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
    497         assert (
    498             exc.response.code == OperationResponse.NOT_LOGGED
    499         ), 'Exception code is not relevant to server answer after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
    500

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:504:27
    503         correct_login = "someLogin"
    504         correct_password = "somePassword"
    505         session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:540:8
    539         # assert
    540         assert (
    541             balance_after == start_balance
    542         ), "After not logged withdraw balance was changed"
    543

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:555:27
    554         correct_login = "someLogin"
    555         correct_password = "somePassword"
    556         session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:578:8
    577         # assert
    578         assert (
    579             exc.response is not None
    580         ), f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
    581         assert (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:581:8
    580         ), f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
    581         assert (
    582             exc.response.code == exception_code
    583         ), f"Exception code is not relevant to server answer for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
    584

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:596:27
    595         correct_login = "someLogin"
    596         correct_password = "somePassword"
    597         session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:628:8
    627         # assert
    628         assert (
    629             balance_after_withdraw == start_balance
    630         ), "After not logged withdraw the balance was changed"

    --------------------------------------------------

    Code scanned:
        Total lines of code: 1336
        Total lines skipped (#nosec): 0
        Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

    Run metrics:
        Total issues (by severity):
            Undefined: 0
            Low: 191
            Medium: 0
            High: 0
        Total issues (by confidence):
            Undefined: 0
            Low: 0
            Medium: 33
            High: 158
    Files skipped (0):

</details>
