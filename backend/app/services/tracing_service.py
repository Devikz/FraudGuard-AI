from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass, field
from typing import Any, Callable, Generator, Optional
from uuid import uuid4

from app.core.config import get_settings


FinishStep = Callable[..., None]


@dataclass
class InvestigationTraceSession:
    """LangSmith parent run for a single investigation, or a local demo trace."""

    trace_id: str
    _parent_run: Any = field(default=None, repr=False)
    _client: Any = field(default=None, repr=False)
    _configured: bool = False

    @contextmanager
    def step(
        self,
        name: str,
        run_type: str,
        *,
        inputs: Optional[dict[str, Any]] = None,
        metadata: Optional[dict[str, Any]] = None,
    ) -> Generator[FinishStep, None, None]:
        if not self._configured or self._parent_run is None:
            yield lambda outputs=None, error=None: None
            return

        child = self._parent_run.create_child(
            name=name,
            run_type=run_type,
            inputs=inputs or {},
            tags=["fraudguard"],
        )
        if metadata:
            child.add_metadata(metadata)
        child.post()

        def finish(outputs: Optional[dict[str, Any]] = None, error: Optional[str] = None) -> None:
            child.end(outputs=outputs or {}, error=error)
            child.patch()

        try:
            yield finish
        except Exception as exc:
            child.end(error=str(exc))
            child.patch()
            raise

    def finish(
        self,
        *,
        metadata: Optional[dict[str, Any]] = None,
        outputs: Optional[dict[str, Any]] = None,
    ) -> None:
        if not self._configured or self._parent_run is None:
            return

        if metadata:
            self._parent_run.add_metadata(metadata)
        self._parent_run.end(outputs=outputs or {})
        self._parent_run.patch()
        if self._client is not None:
            try:
                self._client.flush()
            except Exception:
                pass


class TracingService:
    """LangSmith-ready trace helper with local demo fallback."""

    def __init__(self) -> None:
        self.settings = get_settings()

    def start_trace(self, operation: str) -> str:
        prefix = "langsmith" if self.settings.langsmith_configured else "demo"
        return f"{prefix}-{operation}-{uuid4().hex[:10]}"

    def start_investigation(self, transaction_id: str) -> InvestigationTraceSession:
        if not self.settings.langsmith_configured:
            return InvestigationTraceSession(
                trace_id=f"demo-investigation-{uuid4().hex[:10]}",
                _configured=False,
            )

        try:
            from langsmith import Client
            from langsmith.run_trees import RunTree

            client = Client(
                api_key=self.settings.langsmith_api_key,
                api_url=self.settings.langsmith_endpoint,
                auto_batch_tracing=False,
            )
            parent = RunTree(
                name="investigation",
                run_type="chain",
                inputs={"transaction_id": transaction_id},
                project_name=self.settings.langsmith_project,
                ls_client=client,
                tags=["fraudguard", "investigation"],
            )
            parent.add_metadata({"transaction_id": transaction_id})
            parent.post()

            return InvestigationTraceSession(
                trace_id=str(parent.id),
                _parent_run=parent,
                _client=client,
                _configured=True,
            )
        except Exception:
            return InvestigationTraceSession(
                trace_id=f"demo-investigation-{uuid4().hex[:10]}",
                _configured=False,
            )
