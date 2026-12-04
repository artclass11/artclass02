import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from repairbrief_mcp.server import (
    build_repair_offer_preview,
    get_repair_form_requirements,
)


def test_mcp_tools_expose_preview_and_requirements():
    assert callable(build_repair_offer_preview)
    requirements = get_repair_form_requirements()
    assert requirements["minimum_validity_days"] == 30
    assert "Annex I" in requirements["source"]


def test_stdio_server_handshake_and_requirements_tool():
    async def exercise_server():
        params = StdioServerParameters(command="repairbrief-mcp", args=[])
        async with stdio_client(params) as (read_stream, write_stream):
            async with ClientSession(read_stream, write_stream) as session:
                await session.initialize()
                tools = await session.list_tools()
                assert {tool.name for tool in tools.tools} == {
                    "build_repair_offer_preview",
                    "get_repair_form_requirements",
                }
                result = await session.call_tool(
                    "get_repair_form_requirements", arguments={}
                )
                assert not result.isError
                assert result.structuredContent["minimum_validity_days"] == 30

    asyncio.run(exercise_server())
