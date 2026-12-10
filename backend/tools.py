import os
import requests

from dotenv import load_dotenv
from bs4 import BeautifulSoup
from supabase import create_client


# Load environment variables
load_dotenv()


# 1. WEATHER TOOL
def get_weather(city):

    api_key = os.getenv("WEATHER_API_KEY")

    if not api_key:
        return "Weather API key is missing."

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    response = requests.get(
        url,
        params=params,
        timeout=15
    )

    response.raise_for_status()

    data = response.json()

    temperature = data["main"]["temp"]
    description = data["weather"][0]["description"]

    return {
        "city": city,
        "temperature": temperature,
        "description": description
    }


# 2. WEBSITE SCRAPING TOOL
def scrape_website(url):

    response = requests.get(
        url,
        timeout=15,
        headers={"User-Agent": "Mozilla/5.0"}
    )

    response.raise_for_status()

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )

    title = (
        soup.title.get_text(strip=True)
        if soup.title
        else "No title found"
    )

    content = soup.get_text(
        separator=" ",
        strip=True
    )

    return {
        "title": title,
        "content": content[:2000]
    }


# 3. SUPABASE TOOL
def get_users():

    supabase_url = os.getenv("SUPABASE_URL")
    supabase_key = os.getenv("SUPABASE_KEY")

    if not supabase_url or not supabase_key:
        return "Supabase credentials are missing."

    supabase = create_client(
        supabase_url,
        supabase_key
    )

    response = (
        supabase
        .table("users")
        .select("*")
        .execute()
    )

    return response.data