import aiohttp
import random

class Pokemon:
    pokemons = {}

    def __init__(self, owner):
        self.owner = owner
        self.pokemon_number = random.randint(1, 1000)  # nomor random untuk ambil data dari PokeAPI
        self.name = None
        self.level = 1
        self.is_rare = False
        Pokemon.pokemons[owner] = self

    async def get_name(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as response:
                if response.status == 200:
                    data = await response.json()
                    return data['forms'][0]['name']
                else:
                    return "Pikachu"

    async def info(self):
        if not self.name:
            self.name = await self.get_name()
        return f"{self.owner} memiliki {self.name} (Level {self.level})"

    async def show_img(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as response:
                if response.status == 200:
                    data = await response.json()
                    return data['sprites']['front_default']
                else:
                    return None