"""
CV Drill - 辅助验证脚本

当 Agent 对用户代码的正确性拿不准时，可调用此脚本实际运行代码片段并验证输出。

用法：
    python verify.py --code "用户代码" --test "测试代码"
    python verify.py --file user_answer.py --test "测试代码"

示例：
    python verify.py \
        --code "import numpy as np; result = np.stack([np.ones((3,3)), np.zeros((3,3))], axis=0)" \
        --test "assert result.shape == (2, 3, 3), f'Expected (2,3,3), got {result.shape}'"
"""

import argparse
import sys
import traceback
import io
from contextlib import redirect_stdout, redirect_stderr


def run_verification(user_code: str, test_code: str) -> dict:
    """
    在隔离的命名空间中执行用户代码和测试代码。

    Returns:
        dict: {
            "success": bool,
            "stdout": str,
            "stderr": str,
            "error": str | None,
            "error_type": str | None
        }
    """
    result = {
        "success": False,
        "stdout": "",
        "stderr": "",
        "error": None,
        "error_type": None,
    }

    # 创建隔离的执行命名空间
    namespace = {}

    stdout_capture = io.StringIO()
    stderr_capture = io.StringIO()

    try:
        # 执行用户代码
        with redirect_stdout(stdout_capture), redirect_stderr(stderr_capture):
            exec(user_code, namespace)

        # 执行测试代码（在同一命名空间中，可以访问用户定义的变量）
        with redirect_stdout(stdout_capture), redirect_stderr(stderr_capture):
            exec(test_code, namespace)

        result["success"] = True

    except AssertionError as e:
        result["error"] = str(e) if str(e) else "Assertion failed (no message)"
        result["error_type"] = "AssertionError"

    except Exception as e:
        result["error"] = traceback.format_exc()
        result["error_type"] = type(e).__name__

    finally:
        result["stdout"] = stdout_capture.getvalue()
        result["stderr"] = stderr_capture.getvalue()

    return result


def main():
    parser = argparse.ArgumentParser(description="CV Drill 验证脚本")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--code", type=str, help="用户代码字符串")
    group.add_argument("--file", type=str, help="用户代码文件路径")
    parser.add_argument("--test", type=str, required=True, help="测试代码字符串")

    args = parser.parse_args()

    # 读取用户代码
    if args.file:
        with open(args.file, "r", encoding="utf-8") as f:
            user_code = f.read()
    else:
        user_code = args.code

    # 运行验证
    result = run_verification(user_code, args.test)

    # 输出结果
    if result["success"]:
        print("✅ 验证通过")
        if result["stdout"]:
            print(f"\n--- stdout ---\n{result['stdout']}")
    else:
        print(f"❌ 验证失败 [{result['error_type']}]")
        print(f"\n--- 错误信息 ---\n{result['error']}")
        if result["stdout"]:
            print(f"\n--- stdout ---\n{result['stdout']}")
        if result["stderr"]:
            print(f"\n--- stderr ---\n{result['stderr']}")

    sys.exit(0 if result["success"] else 1)


if __name__ == "__main__":
    main()
