import httpx

from mcp import ClientSession

from mcp.client.auth import (
    OAuthClientProvider,
)

from mcp.client.streamable_http import (
    streamable_http_client,
)

from mcp.shared.auth import (
    OAuthClientMetadata,
)

from .token_storage import (
    FileTokenStorage,
)


SWIGGY_MCP_URL = (
    "https://mcp.swiggy.com/food"
)


oauth_callback_future = None
# ---------------------------------------------------------
# OAuth Redirect Handler
# ---------------------------------------------------------

async def redirect_handler(
    url: str
):

    print()
    print(
        "========================================"
    )
    print(
        "SWIGGY OAUTH LOGIN REQUIRED"
    )
    print(
        "========================================"
    )

    print()
    print(
        "Open this URL in your browser:"
    )

    print()

    print(url)

    print()

    print(
        "========================================"
    )

    print(
        "After authentication, return to the terminal."
    )

    print(
        "========================================"
    )


# ---------------------------------------------------------
# OAuth Callback Handler
# ---------------------------------------------------------

async def callback_handler():

    print()

    print(
        "Waiting for OAuth callback..."
    )

    print(
        "If you have not authenticated yet, "
        "complete authentication in your browser."
    )

    # IMPORTANT:
    #
    # This is only a placeholder.
    #
    # Your Django callback architecture needs
    # a reliable communication mechanism here.
    #
    # We will handle this separately after
    # verifying token persistence.

    raise RuntimeError(
        "OAuth callback handler was reached. "
        "The saved OAuth token was not usable."
    )


# ---------------------------------------------------------
# Create MCP Session
# ---------------------------------------------------------

async def get_mcp_session():

    print()

    print(
        "Connecting to Swiggy MCP..."
    )


    # ---------------------------------------------
    # Token Storage
    # ---------------------------------------------

    token_storage = (
        FileTokenStorage()
    )


    # ---------------------------------------------
    # OAuth Client Metadata
    # ---------------------------------------------

    oauth_client_metadata = OAuthClientMetadata(

    client_name=
        "Swiggy Recommendation System",

    redirect_uris=[
        "http://localhost:8000/api/swiggy/oauth/callback/"
    ],

    grant_types=[
        "authorization_code"
    ],

    response_types=[
        "code"
    ],

    scope=
        "mcp:tools mcp:resources mcp:prompts",
)

    # ---------------------------------------------
    # OAuth Provider
    # ---------------------------------------------

    oauth_provider = (
        OAuthClientProvider(

            server_url=(
                SWIGGY_MCP_URL
            ),

            client_metadata=(
                oauth_client_metadata
            ),

            storage=(
                token_storage
            ),

            redirect_handler=(
                redirect_handler
            ),

            callback_handler=(
                callback_handler
            ),
        )
    )


    # ---------------------------------------------
    # HTTP Client
    # ---------------------------------------------

    http_client = (
        httpx.AsyncClient(

            auth=(
                oauth_provider
            ),

            follow_redirects=True,

        )
    )


    # ---------------------------------------------
    # MCP HTTP Transport
    # ---------------------------------------------

    mcp_client = (
        streamable_http_client(

            SWIGGY_MCP_URL,

            http_client=(
                http_client
            ),

        )
    )


    # ---------------------------------------------
    # Enter MCP Transport
    # ---------------------------------------------

    read_stream, write_stream, _ = (

        await mcp_client.__aenter__()

    )


    # ---------------------------------------------
    # Create Session
    # ---------------------------------------------

    session = ClientSession(

        read_stream,

        write_stream,

    )


    await session.__aenter__()


    # ---------------------------------------------
    # Initialize MCP
    # ---------------------------------------------

    await session.initialize()


    print()

    print(
        "Swiggy MCP session initialized successfully."
    )


    return (

        session,

        http_client,

        mcp_client,

    )


# ---------------------------------------------------------
# Search Restaurants
# ---------------------------------------------------------

async def search_restaurants(

    address_id: str,

    query: str,

):

    session = None

    http_client = None

    mcp_client = None


    try:

        (

            session,

            http_client,

            mcp_client,

        ) = await get_mcp_session()


        print()

        print(
            f"Searching restaurants for: {query}"
        )


        result = await session.call_tool(

            "search_restaurants",

            arguments={

                "addressId":
                    address_id,

                "query":
                    query,

            },

        )


        return result


    finally:


        if session:

            await session.__aexit__(

                None,

                None,

                None,

            )


        if mcp_client:

            await mcp_client.__aexit__(

                None,

                None,

                None,

            )


        if http_client:

            await http_client.aclose()