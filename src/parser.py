from pydantic import BaseModel, Field


class Config(BaseModel):
    width: int
    height: int
    entry: tuple[int, int]
    exit: tuple[int, int]
    output_file: str
    perfect: bool
