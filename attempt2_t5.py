class Edit:
    def __init__(self, title):
        self.title = title

    def describe(self):
        return self.title

class Cut(Edit):
    def __init__(self, title, seconds):
        super().__init__(title)
        self.seconds = seconds

    def describe(self):
        return f"{self.title} ({self.seconds} с)"

class Insert(Edit):
    def __init__(self, title, clip):
        super().__init__(title)
        self.clip = clip

    def describe(self):
        return f"{self.title} [{self.clip}]"

class Editor:
    def __init__(self):
        self.history = []
        self.history_of_cancel = []

    @property
    def applied_count(self):
        return len(self.history)

    def apply(self, edit):
        self.history = self.history + [edit]
        self.history_of_cancel = []
        return edit.describe()

    def undo(self):
        if len(self.history) == 0:
            return None
        self.history_of_cancel = self.history_of_cancel + [self.history[-1]]
        return self.history.pop(-1)

    def redo(self):
        if len(self.history_of_cancel) == 0:
            return None
        self.history = self.history + [self.history_of_cancel[-1]]
        return self.history_of_cancel.pop(-1)

editor = Editor()
cut = Cut("Пауза", 3)
assert editor.apply(cut) == "Пауза (3 с)"
assert editor.undo() is cut
assert editor.redo() is cut
assert editor.undo() is cut
assert editor.apply(Insert("Вступление", "Джингл")) == "Вступление [Джингл]"
assert editor.redo() is None
assert editor.applied_count == 1