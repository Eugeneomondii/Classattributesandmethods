class Song:
    count = 0
    genres = []
    artists = []
    genre_count = {}
    artist_count = {}

    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre

        # 1. Increase total count
        Song.count += 1

        # 2. Add unique genre
        if genre not in Song.genres:
            Song.genres.append(genre)

        # 3. Add unique artist
        if artist not in Song.artists:
            Song.artists.append(artist)

        # 4. Count genres
        if genre in Song.genre_count:
            Song.genre_count[genre] += 1
        else:
            Song.genre_count[genre] = 1

        # 5. Count artists
        if artist in Song.artist_count:
            Song.artist_count[artist] += 1
        else:
            Song.artist_count[artist] = 1
