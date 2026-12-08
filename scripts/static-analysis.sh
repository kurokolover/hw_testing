#!/usr/bin/env bash
set -euo pipefail

report=static-analysis-report.md
log=$(mktemp)
trap 'rm -f -- "$log"' EXIT
status=0
export NO_COLOR=1

printf '# Результаты статического анализа и тестирования\n\n' > "$report"
printf 'Python: %s\n\n' "$(python --version)" >> "$report"

run_check() {
    local title=$1 exit_code=0
    shift
    printf '\n== %s ==\n$ %s\n' "$title" "$*"
    "$@" > "$log" 2>&1 || exit_code=$?
    cat "$log"
    printf 'Код возврата: %s\n' "$exit_code"

    {
        printf '## %s\n\n' "$title"
        printf 'Команда: `%s`\n\nКод возврата: **%s**\n\n' "$*" "$exit_code"
        if [[ -s "$log" ]]; then
            sed 's/^/    /' "$log"
            printf '\n\n'
        else
            printf 'Консольный вывод пуст.\n\n'
        fi
    } >> "$report"

    if (( exit_code != 0 )); then
        status=1
    fi
}

run_check Black black --check --diff src tests vulture_whitelist.py
run_check Flake8 flake8 --extend-ignore=CCR001 src
run_check 'Когнитивная сложность' flake8 --select=CCR001 --max-cognitive-complexity=7 src
run_check Pyrefly pyrefly check --config pyrefly.toml
run_check Vulture vulture src vulture_whitelist.py
run_check Bandit bandit -r src
run_check pytest python -m pytest -q

exit "$status"
