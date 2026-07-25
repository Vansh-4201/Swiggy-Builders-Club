from .mcp_client import search_restaurants


async def search_restaurants_service(
    address_id,
    query,
):

    result = await search_restaurants(

        address_id=
            address_id,

        query=
            query,
    )

    return result