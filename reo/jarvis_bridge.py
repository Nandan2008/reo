"""Bridge connecting JARVIS's 231 advanced tools into Reo.

Allows Reo's neural brain and voice pipeline to seamlessly invoke any tool
from JARVIS (desktop automation, file processor, media control, quick settings,
action history, deep search, and ambient monitors) alongside Reo's native tools.
"""

from __future__ import annotations

import asyncio
import importlib
import json
import logging
import pkgutil
from typing import Any

from .jarvis_core.tools import context as tool_context, registry

log = logging.getLogger(__name__)

_INITIALIZED = False


async def _hub_model_stub(prompt: str, max_tokens: int = 400) -> str:
    return prompt


class _ReoHub:
    """Lightweight runtime service container powering Reo's extended tools."""

    def __init__(self) -> None:
        from .jarvis_core.agents import AgentManager, PlanManager
        from .jarvis_core.background_tasks import BackgroundTaskEngine, TaskRunner
        from .jarvis_core.clipboard import ClipboardHistory
        from .jarvis_core.confirmation import UndoStack
        from .jarvis_core.config import DATA_DIR, DB_PATH, ensure_dirs
        from .jarvis_core.file_index import FileIndex
        from .jarvis_core.mcp_client import McpManager
        from .jarvis_core.memory import MemoryStore
        from .jarvis_core.model_ladder import ModelLadder
        from .jarvis_core.outcome_verify import OutcomeVerifier
        from .jarvis_core.routines import RoutineEngine
        from .jarvis_core.scheduler import Scheduler
        from .jarvis_core.skills import SkillRegistry
        from .jarvis_core.store import Store
        from .jarvis_core.timers import TimerManager
        from .jarvis_core.vision import ScreenHistory

        ensure_dirs()
        self.store = Store(DB_PATH)
        self.memory = MemoryStore(DATA_DIR / "memory.db")
        self.scheduler = Scheduler(DATA_DIR / "scheduler.db")
        self.file_index = FileIndex(DATA_DIR / "file_index.db")
        self.clipboard = ClipboardHistory(DATA_DIR / "clipboard.db")
        self.skills = SkillRegistry(DATA_DIR / "skills")
        self.agents = AgentManager()
        self.plans = PlanManager()
        self.timers = TimerManager(DATA_DIR / "reminders.db")
        self.bg_engine = BackgroundTaskEngine(DATA_DIR / "bg_tasks.db")
        self.bg_runner = TaskRunner(self.bg_engine)
        self.undo_stack = UndoStack()
        self.ladder = ModelLadder()
        self.verifier = OutcomeVerifier()
        self.routines = RoutineEngine(self.scheduler, run_model_fn=_hub_model_stub)
        self.screen_history = ScreenHistory(DATA_DIR / "screen_history.db")
        self.mcp = McpManager()
        self.ha = None
        self.telegram = None
        self.com = None
        self.router = None

    def close(self) -> None:
        for attr in ("store", "memory", "scheduler", "file_index", "clipboard", "timers", "bg_engine", "screen_history"):
            svc = getattr(self, attr, None)
            if svc is None:
                continue
            for method_name in ("close", "stop"):
                fn = getattr(svc, method_name, None)
                if callable(fn):
                    try:
                        fn()
                    except Exception:
                        pass
            db = getattr(svc, "_db", None) or getattr(svc, "_conn", None)
            if db is not None and hasattr(db, "close"):
                try:
                    db.close()
                except Exception:
                    pass


def _ensure_hub() -> None:
    if getattr(tool_context, "_hub", None) is not None:
        return
    try:
        import atexit

        hub = _ReoHub()
        tool_context._hub = hub
        tool_context.bind_settings(hub.store.get_settings)
        atexit.register(hub.close)
    except Exception as exc:
        log.debug("Reo runtime hub init skipped: %s", exc)


def ensure_loaded():
    """Import all Reo extended tool modules to populate registry.REGISTRY."""
    global _INITIALIZED
    _ensure_hub()
    if _INITIALIZED:
        return
    import reo.jarvis_core.tools as tmod
    for _, name, _ in pkgutil.iter_modules(tmod.__path__):
        try:
            importlib.import_module(f"reo.jarvis_core.tools.{name}")
        except Exception:
            pass
    _INITIALIZED = True


def is_jarvis_tool(name: str) -> bool:
    """Return True if name is a registered JARVIS tool."""
    ensure_loaded()
    return name in registry.REGISTRY


def get_jarvis_tools() -> list[dict[str, Any]]:
    """Return OpenAI/Reo compatible tool definitions for all JARVIS tools."""
    ensure_loaded()
    definitions = []
    for name, tool_obj in sorted(registry.REGISTRY.items()):
        # Convert to OpenAI compatible function format
        schema = tool_obj.schema()
        definitions.append({
            "name": name,
            "description": tool_obj.description,
            "input_schema": schema.get("parameters", {"type": "object", "properties": {}}),
        })
    return definitions


def run_jarvis_tool(name: str, args: dict[str, Any]) -> str:
    """Execute any registered JARVIS tool synchronously and return stringified result."""
    ensure_loaded()
    tool_obj = registry.REGISTRY.get(name)
    if not tool_obj:
        return f"Unknown Reo tool: {name}"

    try:
        validated_args = tool_obj.validate(args or {})
    except Exception as exc:
        return f"Invalid arguments for {name}: {exc}"

    try:
        try:
            loop = asyncio.get_running_loop()
        except RuntimeError:
            loop = None

        if loop and loop.is_running():
            import concurrent.futures
            with concurrent.futures.ThreadPoolExecutor(max_workers=1) as pool:
                result = pool.submit(asyncio.run, tool_obj.handler(validated_args)).result()
        else:
            result = asyncio.run(tool_obj.handler(validated_args))

        if isinstance(result, (dict, list)):
            return json.dumps(result, ensure_ascii=False)
        return str(result)
    except Exception as exc:
        return f"Tool {name} error: {exc}"
