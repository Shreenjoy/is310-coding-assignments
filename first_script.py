# Scripting Python Foundations homework
# Uses tennis movies instead of my favorite movies list

tennis_movies = [
    {"title": "Strangers on a Train", "release_year": 1951},
    {"title": "Wimbledon", "release_year": 2004},
    {"title": "Match Point", "release_year": 2005},
    {"title": "Battle of the Sexes", "release_year": 2017},
    {"title": "Borg vs McEnroe", "release_year": 2017},
    {"title": "King Richard", "release_year": 2021},
    {"title": "Challengers", "release_year": 2024},
]


def check_release(movie):
    """Print whether a movie came out before 2000 and return its title only if it did not."""
    if movie["release_year"] < 2000:
        print(f"{movie['title']}: This movie was released before 2000")
        return None
    print(f"{movie['title']}: This movie was released after 2000")
    return movie["title"]


recent_movies = []

for movie in tennis_movies:
    result = check_release(movie)
    if result is not None:
        recent_movies.append(result)

print(recent_movies)
