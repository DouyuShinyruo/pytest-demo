"""启动后只休眠、不监听任何端口的假服务。

仅供 tests/test_process_utils.py 验证 start_service 的超时分支使用，
由 start_service 以 `python -m tests.hanging_service` 拉起。
"""
import time

if __name__ == "__main__":
    while True:
        time.sleep(60)
