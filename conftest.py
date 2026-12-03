#pytest_exception_interact
import allure
import pytest
from time import strftime
from pathlib import Path

def pytest_exception_interact(node, call, report):
    if call.when != "call":
        return
    with allure.step("Информация о падении теста"):
        reports_dir = Path("reports")
        reports_dir.mkdir(parents=True, exist_ok=True)

        stamp = strftime("%Y%m%d_%H%M%S")
        safe_name = node.nodeid.replace("/", "_").replace("::", "_")
        logfile=reports_dir/f"{safe_name}_{stamp}"
        logfile.write_text(report.caplog, encoding="utf-8")
        allure.attach(report.caplog, "лог теста с ошибкой", allure.attachment_type.TEXT)

        allure.attach(str(call.excinfo.value), "Текст ошибки")
