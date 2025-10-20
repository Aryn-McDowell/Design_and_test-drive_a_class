from lib.music import Music

def test_check_class():
    mymusic = Music()
    assert isinstance(mymusic,Music)

def test_add_music():
    mymusic = Music()
    mymusic.add_music("Song")
    result = mymusic.list_tracks()
    assert result == ["Song"]

def test_list_tracks_empty():
    mymusic = Music()
    result = mymusic.list_tracks()
    assert result == "List is empty"

def test_add_music_mulitple():
    mymusic = Music()
    mymusic.add_music("Song")
    mymusic.add_music("Song 2")
    result = mymusic.list_tracks()
    assert result == ["Song", "Song 2"]

def test_add_music_is_dupe():
    mymusic = Music()
    mymusic.add_music("Song")
    mymusic.add_music("Song")
    result = mymusic.list_tracks()
    assert result == ["Song"]

def test_add_music_not_valid():
    mymusic = Music()
    result = mymusic.add_music(12)
    assert result == "Not Valid"