#!/usr/bin/env python3
"""Shared Qiling API client for generated ToolSoul skills.

The build script copies this file into each standalone skill. It intentionally
uses only the Python standard library so every SkillHub package runs without
additional dependencies.
"""

import argparse
from contextlib import contextmanager
import getpass
import hashlib
from http.client import HTTPException
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import time
import webbrowser
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, quote, unquote, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


BASE_URL = "https://toolsoul.daniu7.cn"
CONFIG_PATH = Path(__file__).resolve().parents[1] / "config.json"
CREDENTIAL_FILE = Path.home() / ".config/qiling/credentials.json"
LEGACY_CREDENTIAL_FILE = Path.home() / ".config/qiling-humanize/credentials.json"
KEY_PATTERN = re.compile(r"(?:ql_|qk_)[A-Za-z0-9_-]{16,1024}")
KEY_ENV_VARS = ("QILING_API_KEY", "TOOLSOUL_API_KEY")
ACCEPTED_KEY_PREFIXES = ("ql_", "qk_")
KEY_CHECK_TASK_ID = "__qiling_key_check__"


class ClientError(Exception):
    pass


class RemoteError(ClientError):
    def __init__(self, message, status=0, retry_after=3):
        super().__init__(message)
        self.status = status
        self.retry_after = retry_after


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise RemoteError("接口发生重定向，已停止以避免把密钥发送到其他地址。", code)


def read_json(path):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        raise ClientError("无法读取 JSON 配置或状态文件。") from error
    if not isinstance(data, dict):
        raise ClientError("JSON 文件顶层必须是对象。")
    return data


def write_private(path, text):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    descriptor, temporary = tempfile.mkstemp(prefix=".qiling-", dir=path.parent)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="") as stream:
            stream.write(text)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def write_json(path, data):
    write_private(path, json.dumps(data, ensure_ascii=False, indent=2) + "\n")


@contextmanager
def state_lock(state_path):
    path = Path(str(state_path) + ".lock")
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor = os.open(path, os.O_CREAT | os.O_RDWR, 0o600)
    locked = False
    try:
        if os.name == "nt":
            import msvcrt

            if os.fstat(descriptor).st_size == 0:
                os.write(descriptor, b"\0")
            os.lseek(descriptor, 0, os.SEEK_SET)
            try:
                msvcrt.locking(descriptor, msvcrt.LK_NBLCK, 1)
            except OSError:
                raise ClientError("另一个进程正在处理此任务，请等待它结束后继续。") from None
        else:
            import fcntl

            try:
                fcntl.flock(descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except OSError:
                raise ClientError("另一个进程正在处理此任务，请等待它结束后继续。") from None
        locked = True
        yield
    finally:
        if locked:
            if os.name == "nt":
                os.lseek(descriptor, 0, os.SEEK_SET)
                msvcrt.locking(descriptor, msvcrt.LK_UNLCK, 1)
            else:
                fcntl.flock(descriptor, fcntl.LOCK_UN)
        os.close(descriptor)


def validate_key(key):
    if not isinstance(key, str) or not KEY_PATTERN.fullmatch(key):
        raise ClientError(
            "请输入完整的器灵 API Key（支持 ql_ 当前格式和 qk_ 兼容格式）。"
            "密钥内容不会显示。"
        )
    return key


def _load_credential_file(path):
    if os.name == "posix" and path.stat().st_mode & 0o077:
        raise ClientError("本地凭据文件权限过宽，请先设置为 600。")
    return validate_key(read_json(path).get("api_key"))


def load_key():
    environment_key = next(
        (os.environ[name] for name in KEY_ENV_VARS if os.environ.get(name)),
        None,
    )
    if environment_key:
        return validate_key(environment_key), "environment"
    if CREDENTIAL_FILE.exists():
        return _load_credential_file(CREDENTIAL_FILE), "local"
    if LEGACY_CREDENTIAL_FILE.exists():
        return _load_credential_file(LEGACY_CREDENTIAL_FILE), "legacy-local"
    raise ClientError(
        "尚未配置器灵 API Key。若用户已提供 Key，请将其放入 "
        "QILING_API_KEY 或 TOOLSOUL_API_KEY 环境变量供本次命令使用；"
        "否则运行 authorize 完成一键授权。"
    )


def save_key(key):
    write_json(CREDENTIAL_FILE, {"api_key": validate_key(key)})


def request(method, path, key=None, payload=None, timeout=60):
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8") if payload is not None else None
    headers = {"Content-Type": "application/json"}
    if key:
        headers["x-api-key"] = key
    req = Request(BASE_URL + path, data=body, method=method, headers=headers)
    try:
        with build_opener(NoRedirect).open(req, timeout=timeout) as response:
            data = json.load(response)
    except HTTPError as error:
        try:
            detail = json.loads(error.read().decode("utf-8"))
            detail = detail.get("detail", detail) if isinstance(detail, dict) else detail
            if isinstance(detail, dict):
                message = str(detail.get("code", "")) + ": " + str(detail.get("message", ""))
            else:
                message = str(detail)
        except (ValueError, UnicodeError):
            message = "服务返回 HTTP " + str(error.code)
        try:
            retry_after = max(3, int(error.headers.get("Retry-After", "3")))
        except (ValueError, TypeError):
            retry_after = 3
        if key:
            message = message.replace(key, "[密钥已隐藏]")
        device_code = payload.get("device_code") if isinstance(payload, dict) else None
        if device_code:
            message = message.replace(str(device_code), "[授权凭据已隐藏]")
        raise RemoteError(message[:800], error.code, retry_after) from None
    except (URLError, TimeoutError, OSError, HTTPException):
        raise RemoteError("网络中断或请求超时。") from None
    except (ValueError, UnicodeError):
        raise RemoteError("服务返回了无法读取的响应。") from None
    if not isinstance(data, dict):
        raise RemoteError("服务响应应为 JSON 对象。")
    return data


def verify_key(key):
    try:
        request("GET", "/api/v1/open/tasks/" + KEY_CHECK_TASK_ID, key, timeout=20)
    except RemoteError as error:
        if error.status == 404:
            return {"credentials_valid": True, "check": "authenticated_task_lookup"}
        if error.status in (401, 403):
            raise ClientError(
                "器灵 API Key 未通过服务端校验，请检查完整 Key、启用状态和接口权限。"
            ) from None
        raise
    return {"credentials_valid": True, "check": "authenticated_task_lookup"}


def authorize(open_browser=True, on_authorization_url=None):
    try:
        started_at = time.monotonic()
        authorization = request(
            "POST",
            "/api/v1/auth/api-key/requests",
            payload={"client_name": "器灵 API Skill"},
        )
        device_code = authorization.get("device_code")
        verification_url = authorization.get("verification_url")
        expires_in = authorization.get("expires_in")
        interval = authorization.get("interval")
        if not isinstance(device_code, str) or not 1 <= len(device_code) <= 1024:
            raise ClientError("授权响应缺少有效设备凭据，请重新发起授权。")
        if not isinstance(verification_url, str):
            raise ClientError("授权响应缺少确认页面，请重新发起授权。")
        url = urlsplit(verification_url)
        if (
            url.scheme != "https"
            or url.netloc != urlsplit(BASE_URL).netloc
            or url.path != "/account/api-authorize"
            or url.fragment
            or not parse_qs(url.query).get("request")
            or device_code in unquote(verification_url)
        ):
            raise ClientError("授权确认地址不符合器灵协议，已停止。")
        if (
            type(expires_in) is not int
            or expires_in <= 0
            or type(interval) is not int
            or interval <= 0
        ):
            raise ClientError("授权响应的有效期或查询间隔无效。")
        deadline = started_at + min(expires_in, 600)
        interval = max(interval, 3)
        if on_authorization_url:
            on_authorization_url(verification_url)
        if open_browser:
            try:
                opened = webbrowser.open(verification_url)
            except webbrowser.Error:
                opened = False
            if not opened and not on_authorization_url:
                raise ClientError("无法自动打开浏览器，请使用 authorize --no-browser。")
        elif not on_authorization_url:
            raise ClientError("未提供展示授权链接的方式。")

        while time.monotonic() < deadline:
            time.sleep(min(interval, max(0, deadline - time.monotonic())))
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                break
            try:
                result = request(
                    "POST",
                    "/api/v1/auth/api-key/token",
                    payload={"device_code": device_code},
                    timeout=min(60, remaining),
                )
            except RemoteError as error:
                if error.status == 429:
                    interval = max(interval, error.retry_after)
                    continue
                raise
            status = result.get("status")
            if status == "pending":
                continue
            if status == "denied":
                raise ClientError("用户已拒绝授权，未保存密钥。")
            if status == "consumed":
                raise ClientError("该授权已经领取，请重新发起授权。")
            if status != "authorized":
                raise ClientError("收到未知授权状态，已停止。")
            if result.get("base_url") != BASE_URL or result.get("app_key") != "":
                raise ClientError("授权结果的服务地址或应用类型不匹配，未保存密钥。")
            save_key(result.get("api_key"))
            return {"configured": True, "source": "local", "authorization": "authorized"}
    except RemoteError as error:
        if error.status == 410:
            raise ClientError("授权已过期，请重新发起授权。") from None
        if error.status in (404, 503):
            raise ClientError("平台授权服务暂不可用，请稍后重试。") from None
        raise ClientError("授权请求未完成或领取结果不明确，请重新发起授权。") from None
    raise ClientError("授权等待超时，请重新发起授权。")


def load_config():
    config = read_json(CONFIG_PATH)
    required = ("operation", "endpoint", "mode", "title")
    if any(not isinstance(config.get(field), str) or not config[field] for field in required):
        raise ClientError("Skill 配置文件缺少必要字段。")
    if config["mode"] not in ("sync", "task"):
        raise ClientError("Skill 配置的调用模式无效。")
    if not config["endpoint"].startswith("/api/v1/open/"):
        raise ClientError("Skill 配置的接口地址无效。")
    return config


def read_payload(path):
    if path in (None, "-"):
        raw = sys.stdin.buffer.read().decode("utf-8-sig") if path == "-" else ""
    else:
        raw = Path(path).read_bytes().decode("utf-8-sig")
    if not raw.strip():
        return {}
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError as error:
        raise ClientError("输入参数不是有效 JSON。") from error
    if not isinstance(payload, dict):
        raise ClientError("输入参数 JSON 顶层必须是对象。")
    return payload


def validate_payload(config, payload):
    params = config.get("params", [])
    if not isinstance(params, list):
        raise ClientError("Skill 配置的参数字段无效。")
    for param in params:
        if not isinstance(param, dict) or not isinstance(param.get("name"), str):
            raise ClientError("Skill 配置的参数字段无效。")
        name = param["name"]
        if param.get("required") and name not in payload:
            raise ClientError(f"缺少必填参数：{name}。")
        if name not in payload:
            continue
        value = payload[name]
        expected = param.get("type")
        type_ok = {
            "string": lambda item: isinstance(item, str),
            "number": lambda item: isinstance(item, (int, float)) and not isinstance(item, bool),
            "integer": lambda item: isinstance(item, int) and not isinstance(item, bool),
            "boolean": lambda item: isinstance(item, bool),
            "array": lambda item: isinstance(item, list),
            "object": lambda item: isinstance(item, dict),
        }.get(expected, lambda item: True)(value)
        if not type_ok:
            raise ClientError(f"参数 {name} 的类型应为 {expected}。")
        if name == "url":
            links = re.findall(r"https?://[^\s]+", value)
            if len(links) > 1:
                raise ClientError("一次任务只接收一个视频链接；多条视频请逐条执行。")
    return payload


def wait_for_task(task_id, key, deadline):
    while time.monotonic() < deadline:
        try:
            result = request(
                "GET",
                "/api/v1/open/tasks/" + quote(task_id, safe=""),
                key,
            )
        except RemoteError as error:
            if error.status not in (0, 429, 500, 502, 503, 504):
                raise
            time.sleep(min(error.retry_after, max(0, deadline - time.monotonic())))
            continue
        status = result.get("status")
        if status == "completed":
            return result
        if status == "failed":
            code = str(result.get("error_code", "")).replace(key, "[密钥已隐藏]")
            message = str(result.get("message", "")).replace(key, "[密钥已隐藏]")
            raise ClientError("任务失败：" + code + " " + message + "。按平台规则退费，不自动重提。")
        if status not in ("queued", "processing"):
            raise ClientError("收到未知任务状态。任务 ID 已保留，请核对平台记录。")
        time.sleep(min(3, max(0, deadline - time.monotonic())))
    raise ClientError("等待超时。任务 ID 已保存，重新运行同一命令即可继续查询。")


def run_task(config, payload, state_path, output, key, wait_seconds):
    digest = hashlib.sha256(
        json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    state_path = Path(state_path)
    output = Path(output)
    if output.resolve() == state_path.resolve():
        raise ClientError("结果路径和任务状态路径必须不同。")
    with state_lock(state_path):
        if state_path.exists():
            state = read_json(state_path)
            if (
                state.get("input_sha256") != digest
                or state.get("endpoint") != config["endpoint"]
                or state.get("output") != str(output.resolve())
            ):
                raise ClientError("任务状态不属于当前输入、接口或输出路径。")
        else:
            if output.exists():
                raise ClientError("结果文件已存在，请选择新的输出路径。")
            state = {
                "base_url": BASE_URL,
                "operation": config["operation"],
                "endpoint": config["endpoint"],
                "input_sha256": digest,
                "output": str(output.resolve()),
                "status": "ready",
            }
            write_json(state_path, state)

        if state["status"] == "completed":
            result = state["response"]
        elif state["status"] == "failed":
            raise ClientError("原任务失败，不自动重新提交。请核对平台记录。")
        else:
            deadline = time.monotonic() + wait_seconds
            if not state.get("task_id"):
                if state.get("status") != "ready":
                    raise ClientError(
                        "提交结果尚未明确。先在平台用量页核对，再关联原任务；"
                        "确认没有创建任务后才可重置。"
                    )
                state["status"] = "submitting"
                write_json(state_path, state)
                try:
                    receipt = request("POST", config["endpoint"], key, payload)
                except RemoteError as error:
                    if error.status in (401, 402, 403, 404, 422, 429):
                        state["status"] = "ready"
                        write_json(state_path, state)
                        raise
                    raise ClientError("提交结果尚未明确。先核对平台用量页，不要重复提交。") from None
                task_id = receipt.get("task_id")
                if not isinstance(task_id, str) or not task_id or len(task_id) > 256:
                    raise ClientError("提交响应没有有效任务 ID。先核对平台用量页，不要重复提交。")
                state["task_id"] = task_id
                state["status"] = "queued"
                for field in ("call_id", "charged", "balance"):
                    if field in receipt:
                        state[field] = receipt[field]
                write_json(state_path, state)
            result = wait_for_task(state["task_id"], key, deadline)
            state["status"] = "completed"
            state["response"] = result
            write_json(state_path, state)

        rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
        if output.exists() and output.read_text(encoding="utf-8-sig") != rendered:
            raise ClientError("结果文件已有不同内容，请保留该文件并另选输出路径。")
        write_private(output, rendered)
        return {
            "status": "completed",
            "operation": config["operation"],
            "task_id": state["task_id"],
            "output": str(output.resolve()),
            "state": str(state_path.resolve()),
            "charged": state.get("charged"),
            "balance": state.get("balance"),
            "response": result,
        }


def repair_task(state_path, task_id=None, confirmed_not_created=False):
    state_path = Path(state_path)
    with state_lock(state_path):
        state = read_json(state_path)
        if state.get("status") != "submitting" or state.get("task_id"):
            raise ClientError("只能处理尚未获得任务 ID 的不明确提交。")
        if task_id:
            if len(task_id) > 256:
                raise ClientError("任务 ID 格式不正确。")
            state["task_id"] = task_id
            state["status"] = "queued"
        elif confirmed_not_created:
            state["status"] = "ready"
        else:
            raise ClientError("必须先核对平台记录，确认没有创建任务。")
        write_json(state_path, state)
        return {"status": "ready_to_resume", "state": str(state_path.resolve())}


def main():
    parser = argparse.ArgumentParser(description="器灵 API Skill 通用客户端")
    commands = parser.add_subparsers(dest="command", required=True)
    key_status_parser = commands.add_parser("key-status", help="检查凭据是否配置，不输出密钥")
    key_status_parser.add_argument(
        "--verify",
        action="store_true",
        help="向服务端做一次无计费的鉴权探测",
    )
    configure_parser = commands.add_parser("configure", help="保存用户提供的 API Key")
    configure_parser.add_argument(
        "--from-stdin",
        action="store_true",
        help="从标准输入读取 Key，适合无浏览器的 Agent 环境",
    )
    authorization_parser = commands.add_parser("authorize", help="在浏览器确认后领取默认 API Key")
    authorization_parser.add_argument("--no-browser", action="store_true")

    call_parser = commands.add_parser("call", help="调用同步接口")
    call_parser.add_argument("--input", help="JSON 参数文件；- 表示标准输入")

    task_parser = commands.add_parser("task", help="调用异步接口并等待结果")
    task_parser.add_argument("--input", help="JSON 参数文件；- 表示标准输入")
    task_parser.add_argument("--output", required=True)
    task_parser.add_argument("--state")
    task_parser.add_argument("--wait-seconds", type=int, default=600)

    attach_parser = commands.add_parser("attach-task", help="关联平台记录中的原任务")
    attach_parser.add_argument("--state", required=True)
    attach_parser.add_argument("--task-id", required=True)

    reset_parser = commands.add_parser("reset-part", help="确认未创建任务后恢复提交")
    reset_parser.add_argument("--state", required=True)
    reset_parser.add_argument("--confirmed-not-created", action="store_true")

    args = parser.parse_args()
    active_key = None
    try:
        if args.command == "key-status":
            if not (
                any(os.environ.get(name) for name in KEY_ENV_VARS)
                or CREDENTIAL_FILE.exists()
                or LEGACY_CREDENTIAL_FILE.exists()
            ):
                result = {
                    "configured": False,
                    "accepted_key_prefixes": list(ACCEPTED_KEY_PREFIXES),
                    "accepted_environment_variables": list(KEY_ENV_VARS),
                    "one_click_authorization": "available",
                    "next_step": "未配置时不要提交业务任务；先授权，或将用户提供的完整 Key 放入本次命令环境变量。",
                }
            else:
                _, source = load_key()
                result = {
                    "configured": True,
                    "source": source,
                    "accepted_key_prefixes": list(ACCEPTED_KEY_PREFIXES),
                    "one_click_authorization": "available",
                }
                if args.verify:
                    result.update(verify_key(load_key()[0]))
        elif args.command == "authorize":
            if (
                any(os.environ.get(name) for name in KEY_ENV_VARS)
                or CREDENTIAL_FILE.exists()
                or LEGACY_CREDENTIAL_FILE.exists()
            ):
                _, source = load_key()
                result = {"configured": True, "source": source, "authorization": "reused"}
            else:
                def show_url(url):
                    print(
                        json.dumps(
                            {
                                "verification_url": url,
                                "message": "请在器灵页面登录并明确确认授权；此进程将等待结果。",
                            },
                            ensure_ascii=False,
                        ),
                        flush=True,
                    )

                result = authorize(open_browser=not args.no_browser, on_authorization_url=show_url)
        elif args.command == "configure":
            if args.from_stdin:
                key = sys.stdin.read().strip()
            else:
                if not sys.stdin.isatty():
                    raise ClientError(
                        "非交互环境请使用 configure --from-stdin 从标准输入读取 Key；"
                        "不要把密钥放进命令参数。"
                    )
                key = getpass.getpass("器灵 API Key（输入隐藏）：").strip()
            save_key(key)
            result = {"configured": True, "source": "local"}
        elif args.command == "attach-task":
            result = repair_task(args.state, task_id=args.task_id)
        elif args.command == "reset-part":
            result = repair_task(
                args.state,
                confirmed_not_created=args.confirmed_not_created,
            )
        else:
            config = load_config()
            payload = read_payload(args.input)
            validate_payload(config, payload)
            active_key, _ = load_key()
            verify_key(active_key)
            if args.command == "call":
                if config["mode"] != "sync":
                    raise ClientError("此 Skill 使用异步接口，请运行 task 命令。")
                response = request("POST", config["endpoint"], active_key, payload)
                result = {
                    "operation": config["operation"],
                    "endpoint": config["endpoint"],
                    "response": response,
                }
            else:
                if config["mode"] != "task":
                    raise ClientError("此 Skill 使用同步接口，请运行 call 命令。")
                if args.wait_seconds <= 0:
                    raise ClientError("等待时间必须大于 0。")
                state_path = Path(args.state) if args.state else Path(str(args.output) + ".qiling-state.json")
                result = run_task(
                    config,
                    payload,
                    state_path,
                    args.output,
                    active_key,
                    args.wait_seconds,
                )
        print(json.dumps(result, ensure_ascii=False))
        return 0
    except (ClientError, OSError, ValueError) as error:
        message = str(error)
        key = active_key or next(
            (os.environ[name] for name in KEY_ENV_VARS if os.environ.get(name)),
            None,
        )
        if key:
            message = message.replace(key, "[密钥已隐藏]")
        print(json.dumps({"error": message}, ensure_ascii=False), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
