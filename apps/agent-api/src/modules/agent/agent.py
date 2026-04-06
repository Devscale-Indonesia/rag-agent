import base64
import json

from agents import (
    Agent,
    ModelSettings,
    RawResponsesStreamEvent,
    RunItemStreamEvent,
    Runner,
)
from agents.extensions.memory import SQLAlchemySession
from openai.types.responses import ResponseFunctionToolCall, ResponseTextDeltaEvent
from openinference.instrumentation.litellm import LiteLLMInstrumentor
from openinference.instrumentation.openai_agents import OpenAIAgentsInstrumentor
from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor

from src.core.settings import settings
from src.modules.agent.llm_model import get_model
from src.modules.agent.prompt import INSTRUCTIONS
from src.modules.agent.tools.rag import get_page, search

langfuse_auth = base64.b64encode(
    f"{settings.langfuse_public_key}:{settings.langfuse_secret_key}".encode()
).decode()

exporter = OTLPSpanExporter(
    endpoint=f"{settings.langfuse_base_url}/api/public/otel/v1/traces",
    headers={"Authorization": f"Basic {langfuse_auth}"},
)
provider = TracerProvider()
provider.add_span_processor(SimpleSpanProcessor(exporter))
trace.set_tracer_provider(provider)
OpenAIAgentsInstrumentor().instrument(tracer_provider=provider)
LiteLLMInstrumentor().instrument(tracer_provider=provider)

tracer = trace.get_tracer(__name__)

agent = Agent(
    name="Assistant",
    instructions=INSTRUCTIONS,
    model=get_model(),
    tools=[search, get_page],
    model_settings=ModelSettings(include_usage=True),
)

DATABASE_URL = settings.database_url.replace("postgresql://", "postgresql+asyncpg://")


def _create_session(session_id: str) -> SQLAlchemySession:
    return SQLAlchemySession.from_url(session_id, url=DATABASE_URL, create_tables=True)


async def get_history(session_id: str):
    session = _create_session(session_id)
    return await session.get_items()


async def run_stream(input_text: str, session_id: str):
    session = _create_session(session_id)

    with tracer.start_as_current_span(
        "agent-run",
        attributes={"langfuse.session.id": session_id},
    ):
        runner = Runner.run_streamed(agent, input=input_text, session=session, max_turns=30)

        async for event in runner.stream_events():
            if event.type == "raw_response_event" and isinstance(event, RawResponsesStreamEvent):
                data = event.data
                if isinstance(data, ResponseTextDeltaEvent) and data.delta:
                    yield f"data: {json.dumps({'type': 'text_delta', 'delta': data.delta})}\n\n"

            elif isinstance(event, RunItemStreamEvent):
                if event.name == "tool_called" and isinstance(
                    event.item.raw_item, ResponseFunctionToolCall
                ):
                    yield f"data: {json.dumps({'type': 'tool_call', 'tool_name': event.item.raw_item.name, 'argument': event.item.raw_item.arguments, 'call_id': event.item.raw_item.call_id})}\n\n"

                elif event.name == "tool_output":
                    output = ""
                    if hasattr(event.item, "output"):
                        output = str(event.item.output) if event.item.output else ""
                    elif hasattr(event.item.raw_item, "output"):
                        output = str(event.item.raw_item.output) if event.item.raw_item.output else ""
                    call_id = getattr(event.item.raw_item, "call_id", None) or getattr(event.item, "call_id", None)
                    if output:
                        yield f"data: {json.dumps({'type': 'tool_result', 'call_id': call_id, 'output': output})}\n\n"
