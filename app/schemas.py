from typing import List, Optional, Dict, Any

from pydantic import BaseModel
from pydantic.config import ConfigDict


class Pokemon(BaseModel):
  id: int
  name: str
  types: List[str]
  description: Optional[str] = None
  height: Optional[int] = None
  weight: Optional[int] = None
  species: Optional[str] = None
  abilities: Optional[List[str]] = None
  gender_rate: Optional[int] = None
  stats: Optional[List[Dict[str, Any]]] = None
  official_artwork: Optional[str] = None

  model_config = ConfigDict(from_attributes=True)

class PokemonList(BaseModel):
  count: int
  pokemons: List[Pokemon]

class UserBase(BaseModel):
    username: str
    email: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int

    model_config = ConfigDict(from_attributes=True)