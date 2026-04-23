from __future__ import annotations
from typing import Any
from pydantic import (BaseModel, field_validator, ValidationInfo,
                      model_validator)


class MazeConfig(BaseModel):
    """
    Maze configuration data structure validated using Pydantic.
    """
    width: int
    height: int
    entry: tuple[int, int]
    exit: tuple[int, int]
    output_file: str
    perfect: bool

    @field_validator('width', 'height', mode='before')
    @classmethod
    def size_validator(cls, value: Any, info: ValidationInfo) -> int:
        """Validates width and height format"""
        field = info.field_name

        try:
            result = int(value)
        except ValueError:
            raise ValueError(
                f"{field.upper() if isinstance(field, str) else field} "
                "must be an integer"
            )
        if result < 1:
            raise ValueError(
                f"{field.upper() if isinstance(field, str) else field} "
                "must be a positive integer"
            )
        return result

    @field_validator('entry', 'exit', mode='before')
    @classmethod
    def coordinates_validator(cls,
                              value: Any,
                              info: ValidationInfo) -> tuple[int, int]:
        """Validates entry and exit format"""
        field = info.field_name

        if isinstance(value, tuple) and len(value) == 2:
            if all(isinstance(x, int) for x in value):
                return value

        if isinstance(value, str):
            parts = value.split(",")
            if len(parts) != 2:
                raise ValueError(
                    f"{field.upper() if isinstance(field, str) else field} "
                    "must be in 'x,y' format"
                )
            try:
                x = int(parts[0])
                y = int(parts[1])
                if x < 0 or y < 0:
                    raise Exception
            except Exception:
                raise ValueError(
                    f"{field.upper() if isinstance(field, str) else field} "
                    "coordinates must be positive integers in 'x,y' format"
                )
            return x, y

        raise TypeError(f"{field} must be a tuple of two integers or 'x,y' "
                        "string")

    @field_validator('output_file', mode='after')
    @classmethod
    def output_file_validator(cls, value: Any) -> str:
        """Validates output_file's format"""
        if not isinstance(value, str):
            raise TypeError("The ouput_file must be formatted in a string")
        if not value.endswith('.txt'):
            raise ValueError("The output file must end with '.txt'")
        return value

    @field_validator('perfect', mode='before')
    @classmethod
    def bool_validator(cls, value: Any) -> bool:
        """Validates perfect's format"""
        if isinstance(value, bool):
            return value
        if isinstance(value, str):
            if value.lower() in ("true", "1", "yes"):
                return True
            if value.lower() in ("false", "0", "no"):
                return False
        raise ValueError("PERFECT must be a boolean")

    @model_validator(mode='after')
    def validate_dimensions(self) -> MazeConfig:
        """Checks if dimensions are correct for a maze (not 1x1)"""
        if self.width == 1 and self.height == 1:
            raise ValueError("A maze cannot be 1x1, please select larger "
                             "dimensions")
        return self

    @model_validator(mode='after')
    def validate_entry_exit(self) -> MazeConfig:
        """Checks if entry and exit are different and in the maze"""
        if self.entry == self.exit:
            raise ValueError("ENTRY and EXIT must not be the same")
        if self.entry[0] >= self.width or self.entry[1] >= self.height:
            raise ValueError("ENTRY must not be out of the maze")
        if self.exit[0] >= self.width or self.exit[1] >= self.height:
            raise ValueError("EXIT must not be out of the maze")
        return self


def parse_config_file(path: str) -> MazeConfig:
    """Reads the file at path and returns a MazeConfig parsing it"""
    data = {}
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                if "=" not in line:
                    raise ValueError(f"Invalid line in {path}: {line}")
                key, value = line.split("=", 1)
                data[key.strip().lower()] = value.strip()
    except FileNotFoundError:
        raise FileNotFoundError(f"Config file not found: {path}")
    except PermissionError:
        raise PermissionError(f"Cannot read file: {path}")
    except OSError as e:
        raise RuntimeError(f"Error reading config file: {e}")

    required = ["width", "height", "entry", "exit", "output_file", "perfect"]
    for key in required:
        if key not in data:
            raise ValueError(f"Missing required config key: {key.upper()}")

    return MazeConfig(**data)
