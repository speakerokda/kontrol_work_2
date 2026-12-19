class Track:
    def __init__(self, track_id, minutes):
        self.track_id = track_id
        self.minutes = minutes
        if not isinstance(minutes, int):
            raise ValueError("Минуты должны быть целым чесилом")
        if minutes <= 0:
            raise ValueError("Продолжительность песни положительна")

class Playlist:
    def __init__(self, limit):
        self._limit = limit
        self._free_time = limit
        self.queue = []
        self.track_ids = [track.track_id for track in self.queue]
        if not isinstance(limit, int):
            return ValueError("Лимит должен быть целым числом")
        if limit <= 0:
            return ValueError("Лимит должен быть положителен")
    @property
    def limit(self):
        return self._limit

    @property
    def free_time(self):
        return self._free_time
    
    def add(self, track):
        if not isinstance(track, Track):
            raise TypeError("Трек должен иметь тип Track")
        if track.track_id in self.track_ids:
            raise ValueError("Такой трек уже есть в очереди, его нельзя добавить снова")
        if self._free_time - track.minutes < 0:
            raise ValueError("Слишком большая продолжительность трека")
        else:
            self.queue.append(track)
            self._free_time -= track.minutes

    def play_next(self):
        if len(self.queue) == 0:
            return None
        else:
            next_track_minutes = self.queue[0].minutes
            self._free_time += next_track_minutes
            return self.queue.pop(0)

class Radio:
    def __init__(self, limit):
        self.limit = limit
        self.playlist = Playlist(limit)

    def schedule(self, track):
        if not isinstance(track, Track):
            raise TypeError("В очередь можем добавить только track")
        self.playlist.add(track)

    def broadcast(self):
        return self.playlist.play_next()

radio = Radio(8)
song = Track("A", 3)
radio.schedule(song)
radio.schedule(Track("B", 5))
assert radio.playlist.free_time == 0
assert radio.broadcast() is song
assert radio.playlist.free_time == 3    



    

        