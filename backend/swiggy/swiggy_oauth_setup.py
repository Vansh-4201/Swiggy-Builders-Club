import asyncio
import threading
from urllib.parse import urlparse, parse_qs
from http.server import BaseHTTPRequestHandler, HTTPServer

import httpx
from mcp.client.auth import OAuthClientProvider
from mcp.client.streamable_http import streamable_http_client
from mcp.shared.auth import OAuthClientMetadata

from swiggy.token_storage import FileTokenStorage

SWIGGY_MCP_URL = "https://mcp.swiggy.com/food"

# Holds the (code, state) once the browser redirect hits our local server
_callback_result = {}
_callback_event = threading.Event()


class _CallbackHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/swiggy/oauth/callback/":
            qs = parse_qs(parsed.query)
            _callback_result["code"] = qs.get("code", [None])[0]
            _callback_result["state"] = qs.get("state", [None])[0]
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(b"<h3>Auth complete. You can close this tab and return to the terminal.</h3>")
            _callback_event.set()
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, *args):
        pass  # silence default request logging


def _run_local_server():
    server = HTTPServer(("localhost", 8000), _CallbackHandler)
    while not _callback_event.is_set():
        server.handle_request()


async def redirect_handler(url: str):
    print("\nOpen this URL in your browser to authenticate:\n")
    print(url)
    print("\nWaiting for the redirect back to localhost:8000 ...")


async def callback_handler():
    # Block (in a thread) until the local server captures code+state
    await asyncio.to_thread(_callback_event.wait)
    code = _callback_result.get("code")
    state = _callback_result.get("state")
    if not code:
        raise RuntimeError("No authorization code received.")
    return code, state


async def main():
    server_thread = threading.Thread(target=_run_local_server, daemon=True)
    server_thread.start()

    token_storage = FileTokenStorage()

    oauth_client_metadata = OAuthClientMetadata(
        client_name="Swiggy Recommendation System",
        redirect_uris=["http://localhost:8000/api/swiggy/oauth/callback/"],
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

    http_client = httpx.AsyncClient(auth=oauth_provider, follow_redirects=True)
    mcp_client = streamable_http_client(SWIGGY_MCP_URL, http_client=http_client)

    read_stream, write_stream, _ = await mcp_client.__aenter__()

    from mcp import ClientSession
    session = ClientSession(read_stream, write_stream)
    await session.__aenter__()
    await session.initialize()

    print("\nSwiggy MCP session initialized and tokens saved.")

    await session.__aexit__(None, None, None)
    await mcp_client.__aexit__(None, None, None)
    await http_client.aclose()


if __name__ == "__main__":
    asyncio.run(main())