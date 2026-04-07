from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy import ScalarResult
from sqlmodel import select
from app.database import SessionDep
from app.models import *
from app.auth import encrypt_password, verify_password, create_access_token, AuthDep
from fastapi.security import OAuth2PasswordRequestForm
from typing import Annotated
from fastapi import status

from app.models import Pokemon

pokemon_router = APIRouter(tags=["Pokemon"])


@pokemon_router.get('/pokemon', response_model=list[Pokemon])
def get_pokemon_data(db:SessionDep):
    listpokemon = db.exec(select(Pokemon)).all()
    return listpokemon

@pokemon_router.post('/mypokemon', status_code=status.HTTP_201_CREATED)
def save_mypokemon(db:SessionDep, user:AuthDep,pokeid:PokemonCreate ):
    pokeid = pokeid.pokemon_id
    pokemondetails = db.exec(select(Pokemon).where(Pokemon.pokemon_id == pokeid)).first()
    if not pokemondetails:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f'{pokeid} is not a valid pokemon id'
        )
    try:
        userpokemon = UserPokemon(
            user_id=user.id,
            pokemon_id=pokemondetails.pokemon_id
        )
        db.add(userpokemon)
        db.commit()
        
        return f'{pokemondetails.name} {userpokemon.id}'
 
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid, already saved"
        )


@pokemon_router.get('/mypokemon', response_model=list[Pokemon], status_code=status.HTTP_200_OK)
def list_my_pokemon(db:SessionDep, user:AuthDep):
    listusers = db.exec(select(UserPokemon).where(UserPokemon.user_id == user.id)).all()
    if not listusers:
        return []
    listpokemons = []
    for list in listusers:
        pokemons = db.exec(select(Pokemon).where(Pokemon.pokemon_id == list.pokemon_id)).all()
        listpokemons.extend(pokemons)
    return listpokemons


@pokemon_router.get('/mypokemon/{pokemonid}', response_model=Pokemon, status_code=status.HTTP_200_OK)
def get_my_pokemon(db:SessionDep, user:AuthDep, pokemonid:int):
    my_pokemon = db.exec(select(Pokemon).where(Pokemon.pokemon_id == pokemonid)).first()
    if not my_pokemon:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Error, Pokemon not found"
        ) 
    correct_user = db.exec(select(UserPokemon).where(UserPokemon.user_id == user.id, UserPokemon.pokemon_id == pokemonid)).first()
    if not correct_user:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Forbidden  user"
        )
    return my_pokemon


@pokemon_router.put('/mypokemon', status_code=status.HTTP_200_OK)
def update_mypokemon( db:SessionDep, user:AuthDep, pokemon_update:UpdatePokemon):
    id = pokemon_update.pokemon_id
    userpokemon = db.exec(select(UserPokemon).where(UserPokemon.pokemon_id == id, UserPokemon.user_id == user.id)).first()
    if not userpokemon:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Id {id} is invalid or does not belong to {user.username}"
        )
    pokemon = db.exec(select(Pokemon).where(Pokemon.pokemon_id == id)).first()
    old_name = pokemon.name

    if pokemon_update.name:
        pokemon.name = pokemon_update.name

    if pokemon_update.attack:
        pokemon.attack = pokemon_update.attack

    if pokemon_update.defense:
        pokemon.defense = pokemon_update.defense
    
    if pokemon_update.sp_attack:
        pokemon.sp_attack = pokemon_update.sp_attack
    
    if pokemon_update.sp_defense:
        pokemon.sp_defense = pokemon_update.sp_defense
    
    if pokemon_update.speed:
        pokemon.speed = pokemon_update.speed
    
    if pokemon_update.hp:
        pokemon.hp = pokemon_update.hp

    if pokemon_update.height_m:
        pokemon.height_m = pokemon_update.height_m

    if pokemon_update.weight_kg:
        pokemon.weight_kg = pokemon_update.weight_kg

    if pokemon_update.type1:
        pokemon.type1 = pokemon_update.type1

    if pokemon_update.type2:
        pokemon.type2 = pokemon_update.type2

    try:
        db.add(pokemon)
        db.commit()
        return f"{old_name} renamed to {pokemon.name}"
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code= 500,
            detail="Error when updating pokemon"
        )

    


