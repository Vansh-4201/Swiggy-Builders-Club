import json
import os

from mcp.shared.auth import OAuthClientInformationFull, OAuthToken
from pydantic import TypeAdapter


TOKEN_FILE = os.path.join(
    os.path.dirname(__file__),
    "swiggy_tokens.json",
)


class FileTokenStorage:

    def __init__(self):
        self.tokens = None
        self.client_info = None
        self.load()

    def load(self):
        if not os.path.exists(TOKEN_FILE):
            print("No saved Swiggy OAuth tokens found.")
            return

        try:
            with open(TOKEN_FILE, "r") as f:
                data = json.load(f)

            tokens_data = data.get("tokens")
            if tokens_data:
                self.tokens = OAuthToken.model_validate(tokens_data)

            client_info_data = data.get("client_info")
            if client_info_data:
                self.client_info = OAuthClientInformationFull.model_validate(
                    client_info_data
                )

            print("Loaded saved Swiggy OAuth tokens.")

        except Exception as e:
            print("Could not load saved OAuth data:", e)
            self.tokens = None
            self.client_info = None

    async def get_tokens(self):
        return self.tokens

    async def set_tokens(self, tokens):
        self.tokens = tokens
        self.save()

    async def get_client_info(self):
        return self.client_info

    async def set_client_info(self, client_info):
        self.client_info = client_info
        self.save()

    def save(self):
        data = {
            "tokens": (
                self.tokens.model_dump(mode="json")
                if self.tokens
                else None
            ),
            "client_info": (
                self.client_info.model_dump(mode="json")
                if self.client_info
                else None
            ),
        }

        with open(TOKEN_FILE, "w") as f:
            json.dump(data, f, indent=4)

        print(f"Swiggy OAuth data saved to: {TOKEN_FILE}")