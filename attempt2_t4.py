class Host:
    def __init__(self, host_id):
        self.host_id = host_id
        self.shows = []

class Show:
    def __init__(self, show_id):
        self.show_id = show_id
        self.hosts = []

class Studio:
    def __init__(self):
        self.hosts = {}
        self.shows = {}
        self.shows_objects = []
        self.hosts_objects = []

    def add_host(self, host):
        if not isinstance (host, Host):
            raise TypeError("Хост должен иметь тип Host")
        if host.host_id not in self.hosts:
            self.hosts[host.host_id] = host.shows
            self.hosts_objects.append(host)
        else:
            raise ValueError("Такой ведущий уже зарегистрирован")
        
    def add_show(self, show):
        if not isinstance (show, Show):
            raise TypeError("Шоу должен иметь тип Show")
        if show.show_id not in self.shows:
            self.shows[show.show_id]= show.hosts
            self.shows_objects.append(show)
        else:
            raise ValueError("Такое шоу уже зарегистрировано")

    def join(self, host_id, show_id):
        if host_id not in self.hosts.keys():
            raise ValueError("Такой пользователь не зарегистррован")
        if show_id not in self.shows.keys():
            raise ValueError("Такое шоу не зарегистрировано")
        if host_id in self.shows[show_id]:
            raise ValueError("Этот ведущий уже прикреплен к этому шоу")
        if len(self.shows[show_id]) >= 2:
            raise ValueError("Мы не можем добавить еще одного ведущего, их 2 или более")
        self.hosts[host_id].append(show_id)
        self.shows[show_id].append(host_id)

    def leave(self, host_id, show_id):
        if host_id not in self.shows[show_id]:
            raise ValueError("Такой ведущий не прикреплен к этому шоу")
        self.hosts[host_id].remove(show_id)
        self.shows[show_id].remove(host_id)

    def shows_for(self, host_id):
        if host_id not in self.hosts.keys():
            raise ValueError("Такой пользователь не зарегистррован")
        shows_for_ids = []
        shows_for = []
        for show_id, hosts in self.shows.items():
            if host_id in hosts:
                shows_for_ids.append(show_id)
        for show in self.shows_objects:
            if show.show_id in shows_for_ids:
                shows_for.append(show)

        return shows_for

studio = Studio()
studio.add_host(Host("H1"))
morning = Show("M")
evening = Show("E")
studio.add_show(morning)
studio.add_show(evening)
studio.join("H1", "E")
studio.join("H1", "M")
assert studio.shows_for("H1") == [morning, evening]
studio.leave("H1","M")
assert studio.shows_for("H1") == [evening]
