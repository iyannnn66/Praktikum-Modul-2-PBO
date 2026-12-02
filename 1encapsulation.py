class Student:
    def __init__(self, sid, name, gpa=0.0):
        self.sid = sid
        self.name = name
        self._credits = 0
        self.__gpa = gpa

    def get_gpa(self):
        return self.__gpa

    def set_gpa(self, value):
        if not (0.0 <= value <= 4.0):
            raise ValueError("GPA harus antara 0.0 dan 4.0")
        self.__gpa = round(value, 2)

    def add_credits(self, n):
        if n < 0:
            raise ValueError("Credits tidak boleh negatif")
        self._credits += n

    # Method tambahan dari latihan praktikum
    def classify(self):
        if self.__gpa >= 3.5:
            return "Cum Laude"
        elif self.__gpa >= 2.5:
            return "Good"
        else:
            return "Remedial"


if __name__ == "__main__":
    s = Student("S100", "Ana", 3.1)

    print("ID:", s.sid)
    print("Nama:", s.name)
    print("GPA Awal:", s.get_gpa())

    s.set_gpa(3.75)
    print("GPA Baru:", s.get_gpa())

    s.add_credits(3)
    print("Credits:", s._credits)

    print("Klasifikasi:", s.classify())