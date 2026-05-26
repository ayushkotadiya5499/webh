"""LangGraph orchestration for a single-turn conversation."""

from __future__ import annotations

from typing import Any, TypedDict

from langgraph.graph import END, START, StateGraph

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.groq_service import GroqService


class ConversationState(TypedDict):
    request: ChatRequest
    response: ChatResponse | None


class ConversationGraphRunner:
    """High-level wrapper around the compiled LangGraph conversation flow."""

    def __init__(self, service: GroqService) -> None:
        self._service = service
        self._graph = self._build_graph()

    @property
    def graph(self) -> Any:
        return self._graph

    def _build_graph(self) -> Any:
        graph = StateGraph(ConversationState)

        async def generate_response(state: ConversationState) -> dict[str, ChatResponse]:
            response = await self._service.generate_reply(state["request"])
            return {"response": response}

        graph.add_node("generate_response", generate_response)
        graph.add_edge(START, "generate_response")
        graph.add_edge("generate_response", END)
        return graph.compile()

    async def ainvoke(self, request: ChatRequest) -> ChatResponse:
        """Run the graph and return the assistant message."""

        state = await self._graph.ainvoke({"request": request})
        response = state.get("response")
        if response is None:
            raise RuntimeError("The conversation graph returned no response.")
        return response

    def stream_reply(self, request: ChatRequest):
        """Delegate streaming to the underlying service."""

        return self._service.stream_reply(request)