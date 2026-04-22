from typing import Optional, Tuple, Any
from pydantic import BaseModel, Field, ValidationError, model_validator

class MazeConfig(BaseModel):
    """
    Maze configuration data structure validated by Pydantic.
    """
    width: int = Field(alias="WIDTH", gt=0)
    height: int = Field(alias="HEIGHT", gt=0)
    entry: Any = Field(..., alias="ENTRY",)
    exit: Any = Field(..., alias="EXIT",)
    output_file: str = Field(..., alias="OUTPUT_FILE", min_length=1)
    perfect: Any = Field(..., alias="PERFECT")

    @model_validator(mode="after")
    def validate_all(self) -> 'MazeConfig':

        self.entry = self._parse_coord(self.entry, "ENTRY")
        self.exit = self._parse_coord(self.exit, "EXIT")

        if not self.output_file:
            raise ValueError("OUTPUT_FILE must be a non-empty string")

        self.perfect = self._parse_bool(self.perfect)

        return self

    @staticmethod
    def _parse_coord(value: Any, field: str) -> Tuple[int, int]:
        if isinstance(value, tuple) and len(value) == 2:
            if all(isinstance(x, int) for x in value):
                return value
        if isinstance(value, str):
            parts = value.split(",")
            if len(parts) != 2:
                raise ValueError(f"{field} must be in 'x,y' format")
            try:
                return int(parts[0]), int(parts[1])
            except Exception:
                raise ValueError(f"{field} coordinates must be integers")
        raise ValueError(f"{field} must be a tuple of two integers or 'x,y' string")

    @staticmethod
    def _parse_bool(value: Any) -> bool:
        if isinstance(value, bool):
            return value
        if isinstance(value, str):
            if value.lower() in ("true", "1", "yes"):
                return True
            if value.lower() in ("false", "0", "no"):
                return False
        raise ValueError("PERFECT must be True or False")

def parse_config_file(path: str) -> MazeConfig:
    data = {}
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                if "=" not in line:
                    raise ValueError(f"Invalid line in config: {line}")
                key, value = line.split("=", 1)
                data[key.strip()] = value.strip()
    except FileNotFoundError:
        raise FileNotFoundError(f"Config file not found: {path}")
    except Exception as e:
        raise RuntimeError(f"Error reading config file: {e}")

    required = ["WIDTH", "HEIGHT", "ENTRY", "EXIT", "OUTPUT_FILE", "PERFECT"]
    for key in required:
        if key not in data:
            raise ValueError(f"Missing required config key: {key}")

    try:
        return MazeConfig(**data)
    except ValidationError as e:
        raise ValueError(f"Config validation error: {e}")

