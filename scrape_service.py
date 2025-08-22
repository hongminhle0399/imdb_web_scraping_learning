from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import NoSuchElementException
from time import sleep
import csv

IMDB_MOVIE_CHART_TOP = "https://www.imdb.com/chart/top/"
IMDB_MOVIE_TITLE = "https://www.imdb.com"

driver = webdriver.Firefox()
driver.get(IMDB_MOVIE_CHART_TOP)
try:
    list = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "ipc-metadata-list"))
    )

    for i in range(5):
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        sleep(1)

    movies_details_elements = driver.find_elements(
        by=By.CSS_SELECTOR,
        value=".ipc-metadata-list-summary-item a.ipc-title-link-wrapper",
    )

    movies_details_urls = [md.get_property("href") for md in movies_details_elements]

    list_movies_details = [["id", "title", "place", "year", "rating", "star_cast"]]

    for index, url in enumerate(movies_details_urls):
        driver.get(url)
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.ID, "ipc-wrap-background-id"))
        )

        movie_place_el = None
        try:
            movie_title_el = driver.find_element(
                by=By.CSS_SELECTOR, value="span[data-testid=hero__primary-text]"
            )
        except Exception as e:
            print(f"Movie title error: {e}")

        movie_place_el = None
        try:
            movie_place_el = driver.find_element(
                by=By.CSS_SELECTOR,
                value="li[data-testid=title-details-filminglocations] a.ipc-metadata-list-item__list-content-item",
            )
        except Exception as e:
            print(f"Movie place error: {e}")

        year_el = None
        try:
            year_el = driver.find_element(
                by=By.CSS_SELECTOR,
                value="[data-testid=title-details-releasedate] a.ipc-metadata-list-item__list-content-item",
            )
        except Exception as e:
            print(f"Movie year error: {e}")

        rating_el = None
        try:
            rating_el = driver.find_element(
                by=By.CSS_SELECTOR,
                value="[data-testid=hero-rating-bar__aggregate-rating] span",
            )
        except Exception as e:
            print(f"Rating error: {e}")

        star_cast_el = None
        try:
            star_cast_el = driver.find_elements(
                by=By.CSS_SELECTOR, value="a[data-testid=title-cast-item__actor]"
            )

        except Exception as e:
            print(f"Star cast error: {e}")

        list_movies_details.append(
            [
                index,
                movie_title_el.text if movie_title_el else None,
                movie_place_el.text if movie_place_el else None,
                year_el.text.split(' ')[2] if year_el and len(year_el.text.split(' ')) >= 2 else None,
                rating_el.text if rating_el else None,
                ", ".join([sc.text for sc in star_cast_el]) if star_cast_el else None,
            ]
        )
        sleep(1)

    with open(file="top250_imdb_movies.csv", mode='w', encoding="utf-8") as file:
        writer = csv.writer(file, delimiter=';')
        writer.writerows(list_movies_details)

except Exception as e:
    print(f"error at the page {url}: {e}")

driver.close()
