class Foydalanuvchi:
    def __init__(self, id, login, parol, ism, rol):
        self.id = id
        self.login = login
        self.parol = parol
        self.ism = ism
        self.rol = rol

class Oqituvchi(Foydalanuvchi):
    def __init__(self, id, login, parol, ism):
        super().__init__(id, login, parol, ism, 'oqituvchi')
        self.guruhlar = []

class Oquvchi(Foydalanuvchi):
    def __init__(self, id, login, parol, ism):
        super().__init__(id, login, parol, ism, 'oquvchi')
        self.guruh_id = None
        self.baholar = {}

class Admin(Foydalanuvchi):
    def __init__(self, id, login, parol, ism):
        super().__init__(id, login, parol, ism, 'admin')

class Guruh:
    def __init__(self, id, nomi, kurs):
        self.id = id
        self.nomi = nomi
        self.kurs = kurs
        self.oqituvchi_id = None
        self.oquvchilar = []

class Markaz:
    def __init__(self):
        self.foydalanuvchilar = {}
        self.oqituvchilar = {}
        self.oquvchilar = {}
        self.adminlar = {}
        self.guruhlar = {}
        self.keyingi_id = 1
        self.keyingi_guruh_id = 1
        self._demo_malumot()