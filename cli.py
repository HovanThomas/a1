import typer
import csv
from sqlmodel import select
from app.database import create_db_and_tables, get_cli_session, drop_all
from app.models import *
from app.auth import encrypt_password
import subprocess
import platform

cli = typer.Typer()

@cli.command()
def initialize():
    with get_cli_session() as db:

        drop_all()
        create_db_and_tables()

        bob = User(username='bob', email='bob@mail.com', password=encrypt_password('bobpass'))
        db.add(bob)
        rick = User(username='rick', email='rick@mail.com', password= encrypt_password('rickpass'))
        db.add(rick)
        db.commit()

        with open('pokemon.csv', encoding = 'utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    pokemon = Pokemon()
                    if 'pokemon_id' in row:
                        pokemon.pokemon_id = int(row['pokemon_id'])
                    if 'name' in row:
                        pokemon.name = row['name']
                    if 'attack' in row:
                        pokemon.attack = int(row['attack'])
                    if 'defense' in row:
                        pokemon.defense = int(row['defense'])
                    if 'hp' in row:
                        pokemon.hp = int(row['hp'])
                    if 'height_m' in row and row['height_m'].strip():
                        pokemon.height_m = float(row['height_m'])
                    if 'weight_kg' in row and row['weight_kg'].strip():
                        pokemon.weight_kg = float(row['weight_kg'])
                    if 'sp_attack' in row:
                        pokemon.sp_attack = int(row['sp_attack'])
                    if 'sp_defense' in row:
                        pokemon.sp_defense = int(row['sp_defense'])
                    if 'speed' in row:
                        pokemon.speed = int(row['speed'])
                    if 'type1' in row:
                        pokemon.type1 = row['type1']
                    if 'type2' in row:
                        pokemon.type2 = row['type2']


                    db.add(pokemon)
                except Exception as e:
                    print(f"Unexpected error: {e}")
                    db.rollback()
                    return
            db.commit()
        print("Database Initialized!")
        
@cli.command()
def test():
    try:
        subprocess.run(["npm", "install"], check=True, shell=platform.system() == "Windows")
    except subprocess.CalledProcessError:
        typer.secho("Installing test package failed. Install Node/npm on your PC to continue", fg=typer.colors.RED)
        raise typer.Exit(code=1)
        
    try:
        subprocess.run(["npm", "test"], check=True, shell=platform.system() == "Windows")
    except subprocess.CalledProcessError:
        typer.secho("Tests failed!", fg=typer.colors.RED)
        raise typer.Exit(code=1)
   
if __name__ == "__main__":
    cli()