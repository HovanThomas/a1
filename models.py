from sqlmodel import Field, SQLModel, Relationship
from typing import Optional
from pydantic import EmailStr

class Token(SQLModel):
    access_token: str
    token_type: str
    
class UserPokemon(SQLModel, table=True):
      id: Optional[int] =  Field(default=None, primary_key=True)
      user_id: Optional[int] = Field(foreign_key="user.id")
      pokemon_id: Optional[int] = Field(foreign_key="pokemon.pokemon_id")

class User(SQLModel, table=True):
      id: Optional[int] =  Field(default=None, primary_key=True)
      username: str = Field(index=True, unique=True)
      email: str = Field(index= True, unique=True)
      password: str

class UserCreate(SQLModel):
      username: str
      email: EmailStr = Field(max_length=255)
      password: str = Field(min_length=8, max_length=128)

class Pokemon(SQLModel, table=True):
      pokemon_id: Optional[int] =  Field(default=None, primary_key=True)
      name: str = Field(index= True, unique = True)
      attack: Optional[int] = None
      defense: Optional[int] = None
      sp_attack: Optional[int] = None
      sp_defense: Optional[int] = None
      speed: Optional[int] = None
      hp: Optional[int] = None
      height_m: Optional[float] = None
      weight_kg: Optional[float] = None
      type1: Optional [str] = None
      type2: Optional[str] = None

class PokemonCreate(SQLModel):
    pokemon_id: int     

class UpdatePokemon(SQLModel):
      pokemon_id: Optional[int] =  Field(default=None, primary_key=True)
      name: str = Field(index= True, unique = True)
      attack: Optional[int] = None
      defense: Optional[int] = None
      sp_attack: Optional[int] = None
      sp_defense: Optional[int] = None
      speed: Optional[int] = None
      hp: Optional[int] = None
      height_m: Optional[float] = None
      weight_kg: Optional[float] = None
      type1: Optional [str] = None
      type2: Optional[str] = None   

