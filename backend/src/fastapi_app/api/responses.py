from pydantic import BaseModel


class DetailResponse(BaseModel):
    detail: str


def detail_with_msg(msg: str, field: str = "detail") -> dict:
    msg = str(msg)
    field = str(field)

    return {
        "content": {
            "application/json": {
                "example": {f"{field}": f"{msg}"},
            }
        }
    }


ex_response = {
    429: {
        "description": "Too many requests, for sure..",
        **detail_with_msg("Too many requests"),
        "model": DetailResponse,
    },
}
