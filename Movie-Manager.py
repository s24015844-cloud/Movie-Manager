class Movie:
    def __init__(self, movie_id, title, director, year, genre):
        self.movie_id = movie_id
        self.title = title
        self.director = director
        self.year = year
        self.genre = genre

    def display(self):
        print(f"  -> ID: {self.movie_id}, Title: {self.title}, Director: {self.director}, Year: {self.year}, Genre: {self.genre}\n")
        
class MovieManager:
    def __init__(self):
        self.movies = {}

    def add_movie(self):
        movie_id = input("Enter movie ID: ")
        if movie_id in self.movies:
            print("Movie ID already exists!")
            return

        title = input("Enter title: ")
        
        director = input("Enter director: ")
        while True:
            year = input("Enter release year: ")
            if year.isdigit():
                break
            else:
                print("Enter valid format")
                
        genre = input("Enter genre: ")

        movie = Movie(movie_id, title, director, year, genre)
        self.movies[movie_id] = movie
        print("Movie added!\n")

    def view_movies(self):
        if not self.movies:
            print("No movies found.\n")
        else:
            for movie in self.movies.values():
                movie.display()

    def search_movie(self):
        title = input("Enter title to search: ")
        found = False
        for movie in self.movies.values():
            if movie.title.lower() == title.lower():
                movie.display()
                found = True
        if not found:
            print("Movie not found.\n")

    def update_movie(self):
        movie_id = input("Enter movie ID to update: ")
        if movie_id not in self.movies:
            print("Movie ID not found.\n")
            return

        movie = self.movies[movie_id]
        print("Enter new details (leave blank to keep current value):")
        title = input("New title (current: {}): ".format(movie.title))
        director = input("New director (current: {}): ".format(movie.director))
        year = input("New year (current: {}): ".format(movie.year))
        genre = input("New genre (current: {}): ".format(movie.genre))

        if title:
            movie.title = title
        if director:
            movie.director = director
        if year:
            movie.year = year
        if genre:
            movie.genre = genre

        print("Movie updated!\n")

    def delete_movie(self):
        movie_id = input("Enter movie ID to delete: ")
        if movie_id in self.movies:
            del self.movies[movie_id]
            print("Movie deleted!\n")
        else:
            print("Movie ID not found.\n")

    def menu(self):
        while True:
            print("\nMovie Collection Manager")
            print("  1. Add Movie")
            print("  2. View All Movies")
            print("  3. Search Movie by Title")
            print("  4. Update Movie")
            print("  5. Delete Movie")
            print("  6. Exit")
            choice = input("Choose an option (1-6): ")
            print("")

            if choice == '1':
                self.add_movie()
            elif choice == '2':
                self.view_movies()
            elif choice == '3':
                self.search_movie()
            elif choice == '4':
                self.update_movie()
            elif choice == '5':
                self.delete_movie()
            elif choice == '6':
                print("Goodbye!\n")
                break
            else:
                print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    manager = MovieManager()
    manager.menu()
