from pydantic import BaseModel


class ParticipantSchema(BaseModel):
    first_name: str
    last_name: str
    third_name: str | None
    institute: str
    tg_link: str
    team_name: str
    team_case: str
