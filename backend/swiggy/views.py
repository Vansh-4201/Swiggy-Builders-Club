from django.http import JsonResponse
from django.views.decorators.http import require_GET

from .services import search_restaurants_service


@require_GET
async def search_restaurants_view(request):

    address_id = request.GET.get(
        "address_id"
    )

    query = request.GET.get(
        "query"
    )


    if not address_id:

        return JsonResponse(

            {
                "success": False,

                "error":
                    "address_id is required",
            },

            status=400,

        )


    if not query:

        return JsonResponse(

            {
                "success": False,

                "error":
                    "query is required",
            },

            status=400,

        )


    try:

        result = await (
            search_restaurants_service(

                address_id=address_id,

                query=query,

            )
        )


        return JsonResponse(

            {

                "success": True,

                "data":
                    result.structuredContent,

            }

        )


    except Exception as e:

        import traceback

        print()

        print(
            "================================"
        )

        print(
            "SWIGGY API ERROR"
        )

        print(
            "ERROR:",
            str(e)
        )

        traceback.print_exc()

        print(
            "================================"
        )

        return JsonResponse(

            {

                "success": False,

                "error":
                    str(e),

            },

            status=500,

        )
        
        

from . import mcp_client


async def oauth_callback(request):

    code = request.GET.get("code")
    state = request.GET.get("state")

    print("================================")
    print("OAUTH CALLBACK HIT")
    print("CODE RECEIVED:", bool(code))
    print("STATE RECEIVED:", bool(state))
    print("================================")

    if not code:
        return JsonResponse(
            {
                "success": False,
                "error": "Authorization code missing",
            },
            status=400,
        )

    if mcp_client.oauth_callback_future is not None:

        if not mcp_client.oauth_callback_future.done():

            mcp_client.oauth_callback_future.set_result(
                (code, state)
            )

    return JsonResponse(
        {
            "success": True,
            "message": "OAuth authentication successful. You can close this page.",
        }
    )