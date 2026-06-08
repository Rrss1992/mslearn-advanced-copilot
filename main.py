import json
from os.path import dirname, abspath, join
from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles



current_dir = dirname(abspath(__file__))
wellknown_path = join(current_dir, ".well-known")
historical_data = join(current_dir, "weather.json")

app = FastAPI()
app.mount("/.well-known", StaticFiles(directory=wellknown_path), name="static")


# load historical json data and serialize it:
with open(historical_data, "r") as f:
    data = json.load(f)


def get_item(container: dict, key: str, label: str):
    if key in container:
        return container[key]
    for container_key, value in container.items():
        if container_key.lower() == key.lower():
            return value
    raise HTTPException(status_code=404, detail=f"{label} not found")


def get_country_data(country: str):
    return get_item(data, country, "Country")


def get_city_data(country_data: dict, city: str):
    return get_item(country_data, city, "City")


def get_month_data(city_data: dict, month: str):
    return get_item(city_data, month, "Month")


@app.get('/')
def root():
    """
    Allows to open the API documentation in the browser directly instead of
    requiring to open the /docs path.
    """
    return RedirectResponse(url='/docs', status_code=301)

# I want to document how to run this project so that other developers can get started quickly by reading the README.md file.


# I want to document how to run this project so that other developers can get started quickly by reading the README.md file.
@app.get('/countries')
def countries():
    # return countries with their available cities to ensure all cities are exposed
    return {country: list(country_data.keys()) for country, country_data in data.items()}


@app.get('/countries/{country}')
def cities(country: str):
    country_data = get_country_data(country)
    return list(country_data.keys())


@app.get('/countries/{country}/{city}/{month}')
def monthly_average(country: str, city: str, month: str):
    country_data = get_country_data(country)
    city_data = get_city_data(country_data, city)
    return get_month_data(city_data, month)

# Generate the OpenAPI schema:
openapi_schema = app.openapi()
with open(join(wellknown_path, "openapi.json"), "w") as f:
    json.dump(openapi_schema, f)