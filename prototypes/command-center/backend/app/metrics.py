"""Minimal in-process metrics (prototype). Labels never include tenant/business ids."""
import threading
from collections import defaultdict

_lock = threading.Lock()
_section_status: dict[tuple[str, str], int] = defaultdict(int)
_section_seconds: dict[str, list[float]] = defaultdict(list)
_requests: dict[str, int] = defaultdict(int)
_request_seconds: list[float] = []


def observe_section(section: str, status: str, seconds: float) -> None:
    with _lock:
        _section_status[(section, status)] += 1
        _section_seconds[section].append(seconds)


def observe_request(status_class: str, seconds: float) -> None:
    with _lock:
        _requests[status_class] += 1
        _request_seconds.append(seconds)


def render() -> str:
    with _lock:
        lines = []
        for (sec, st), n in sorted(_section_status.items()):
            lines.append(f'command_center_section_status_total{{section="{sec}",status="{st}"}} {n}')
        for sec, vals in sorted(_section_seconds.items()):
            lines.append(f'command_center_section_duration_seconds_sum{{section="{sec}"}} {sum(vals):.6f}')
            lines.append(f'command_center_section_duration_seconds_count{{section="{sec}"}} {len(vals)}')
        for cls, n in sorted(_requests.items()):
            lines.append(f'http_requests_total{{route="command_center",status_class="{cls}"}} {n}')
        lines.append(f'http_request_duration_seconds_sum{{route="command_center"}} {sum(_request_seconds):.6f}')
        lines.append(f'http_request_duration_seconds_count{{route="command_center"}} {len(_request_seconds)}')
        return "\n".join(lines) + "\n"
