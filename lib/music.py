class Music:
    def __init__(self):
        self.stored_music = []

    def add_music(self, song):
        if not isinstance(song,str):
            return "Not Valid"
        if song not in self.stored_music:
            self.stored_music.append(song)

    def list_tracks(self):
        if len(self.stored_music) == 0:
            return "List is empty"
        return self.stored_music