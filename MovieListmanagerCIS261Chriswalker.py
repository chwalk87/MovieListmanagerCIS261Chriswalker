# movie_manager.py
# Python 3 — run in terminal

def display_heading_and_menu():
    print("\nThe Movie List Program\n")
    print("COMMAND MENU")
    print("show - Show all movies")
    print("add  - Add a movie")
    print("del  - Delete a movie")
    print("exit - Exit program\n")

def prepopulate_movies():
    """Return a list prepopulated with at least three movie titles."""
    return [
        "The Shawshank Redemption",
        "The Godfather",
        "Inception",
    ]

def show_movies(movies):
    """Display all titles with 1-based numbering. If empty, show a message."""
    if not movies:
        print("No movies in the list.")
        return
    print("\nMovies:")
    for i, title in enumerate(movies, start=1):
        print(f"{i}. {title}")

def add_movie(movies):
    """Prompt for a movie title, append to list, then display updated list."""
    title = input("Enter movie title to add: ").strip()
    if not title:
        print("No title entered. Add cancelled.")
        return
    movies.append(title)
    print(f"'{title}' was added.")
    show_movies(movies)

def delete_movie(movies):
    """
    Prompt for the movie number to delete (1-based).
    Validate input and show updated list after successful deletion.
    """
    if not movies:
        print("No movies to delete.")
        return
    show_movies(movies)
    s = input("Enter the number of the movie to delete: ").strip()
    try:
        idx = int(s)
    except ValueError:
        print("Invalid number. Delete cancelled.")
        return
    if 1 <= idx <= len(movies):
        removed = movies.pop(idx - 1)
        print(f"'{removed}' was deleted.")
        show_movies(movies)
    else:
        print(f"Invalid number: {idx}. Please enter a number between 1 and {len(movies)}.")

def main():
    movies = prepopulate_movies()
    display_heading_and_menu()
    while True:
        command = input("Command: ").strip().lower()
        if command == "show":
            show_movies(movies)
        elif command == "add":
            add_movie(movies)
        elif command == "del":
            delete_movie(movies)
        elif command == "exit":
            print("Bye!")
            break
        elif command == "":
            continue
        else:
            print("Not a valid command. Please try again.")

if __name__ == "__main__":
    main()

