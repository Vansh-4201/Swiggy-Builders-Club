import asyncio
import webbrowser
from urllib.parse import parse_qs, urlparse

import httpx

from mcp import ClientSession
from mcp.client.auth import OAuthClientProvider, TokenStorage
from mcp.client.streamable_http import streamable_http_client

from mcp.shared.auth import (
    OAuthClientInformationFull,
    OAuthClientMetadata,
    OAuthToken,
)


SWIGGY_MCP_URL = "https://mcp.swiggy.com/food"


class InMemoryTokenStorage(TokenStorage):
    def __init__(self):
        self.tokens = None
        self.client_info = None

    async def get_tokens(self):
        return self.tokens

    async def set_tokens(self, tokens):
        self.tokens = tokens

    async def get_client_info(self):
        return self.client_info

    async def set_client_info(self, client_info):
        self.client_info = client_info


async def redirect_handler(url: str):
    """
    Open the Swiggy OAuth authorization URL in the browser.
    """
    print("\nOpen this URL in your browser:")
    print(url)

    webbrowser.open(url)


async def callback_handler():
    print("\nAfter completing the Swiggy login and OTP verification,")
    print("paste the FULL callback URL here.")

    callback_url = input("\nCallback URL: ").strip()

    from urllib.parse import urlparse, parse_qs

    parsed = urlparse(callback_url)
    params = parse_qs(parsed.query)

    code = params.get("code", [None])[0]
    state = params.get("state", [None])[0]

    if not code:
        raise RuntimeError(
            "No authorization code found in callback URL."
        )

    return code, state

async def main():

    token_storage = InMemoryTokenStorage()

    oauth_client_metadata = OAuthClientMetadata(
        client_name="Swiggy Recommendation System",
        redirect_uris=["http://localhost:8000/oauth/callback"],
        grant_types=["authorization_code"],
        response_types=["code"],
        scope="mcp:tools mcp:resources mcp:prompts",
    )

    oauth_provider = OAuthClientProvider(
        server_url=SWIGGY_MCP_URL,
        client_metadata=oauth_client_metadata,
        storage=token_storage,
        redirect_handler=redirect_handler,
        callback_handler=callback_handler,
    )

    async with httpx.AsyncClient(
        auth=oauth_provider,
        follow_redirects=True,
    ) as http_client:

        async with streamable_http_client(
            SWIGGY_MCP_URL,
            http_client=http_client,
        ) as (
            read_stream,
            write_stream,
            _,
        ):

            async with ClientSession(
                read_stream,
                write_stream,
            ) as session:

                print("\nInitializing MCP session...")

                await session.initialize()

                print("\nMCP connection successful!")

                # -------------------------------
                # LIST AVAILABLE TOOLS
                # -------------------------------

                print("\nAvailable tools:")

                tools = await session.list_tools()

                for tool in tools.tools:
                    print(f"- {tool.name}")

                # -------------------------------
                # GET USER ADDRESSES
                # -------------------------------

                print("\nCalling get_addresses...")

                result = await session.call_tool(
                    "get_addresses",
                    arguments={},
                )

                print("\n===================================")
                print("GET ADDRESSES RESULT")
                print("===================================")

                print(result)

                # -------------------------------
                # SEARCH RESTAURANTS
                # -------------------------------

                print("\nCalling search_restaurants...")

                restaurant_result = await session.call_tool(
                    "search_restaurants",
                    arguments={
                        "addressId": "d9d86ms1d96mt038fk6g",
                        "query": "pizza",
                    },
                )

                print("\n===================================")
                print("SEARCH RESTAURANTS RESULT")
                print("===================================")

                print(restaurant_result)

    token_storage = InMemoryTokenStorage()

    oauth_client_metadata = OAuthClientMetadata(
        client_name="Swiggy Recommendation System",
        redirect_uris=["http://localhost:8000/oauth/callback"],
        grant_types=["authorization_code"],
        response_types=["code"],
        scope="mcp:tools mcp:resources mcp:prompts",
    )

    oauth_provider = OAuthClientProvider(
        server_url=SWIGGY_MCP_URL,
        client_metadata=oauth_client_metadata,
        storage=token_storage,
        redirect_handler=redirect_handler,
        callback_handler=callback_handler,
    )

    async with httpx.AsyncClient(
        auth=oauth_provider,
        follow_redirects=True,
    ) as http_client:

        async with streamable_http_client(
            SWIGGY_MCP_URL,
            http_client=http_client,
        ) as (
            read_stream,
            write_stream,
            _,
        ):

            async with ClientSession(
                read_stream,
                write_stream,
            ) as session:

                print("\nInitializing MCP session...")

                await session.initialize()

                print("\nMCP connection successful!")

                print("\nAvailable tools:")

                tools = await session.list_tools()

                for tool in tools.tools:
                    print(f"- {tool.name}")

                print("\nCalling get_addresses...")

                result = await session.call_tool(
                    "get_addresses",
                    arguments={},
                )
                restaurant_result = await session.call_tool(
                "search_restaurants",
                arguments={
                "addressId": "d9d86ms1d96mt038fk6g",
                "query": "biryani",
                    },
                )

                print("\n===================================")
                print("SEARCH RESTAURANTS RESULT")
                print("===================================")

                print(restaurant_result)

                print("\nResult:")

                print(result)


if __name__ == "__main__":
    asyncio.run(main())