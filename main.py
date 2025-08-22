import asyncio
import pandas as pd
import matplotlib.pyplot as plot


async def main():
    top250_movies = pd.read_csv(
        "top250_imdb_movies.csv", index_col="id", header=0, delimiter=";"
    )

    top250_movies["year"] = pd.to_numeric(top250_movies["year"], errors="coerce")

    def extract_rating(row):
        return float(str(row).split('\r\n')[0])

    top250_movies["rating"] = top250_movies['rating'].map(extract_rating)

if __name__ == "__main__":
    asyncio.run(main())
