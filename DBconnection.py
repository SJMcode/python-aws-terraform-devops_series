class DBconnection:
    from datetime import datetime
    db = "MySql"

    def __init__(self, ip_address, user_name, password, port):

        self.ip_address = ip_address
        self.user_name = user_name
        self.password = password
        self.port = port

    def connect(self):
        print(
            f"You are connected to {self.db} with user name: {self.user_name} and password: {self.password} on {self.port} port"
        )

    @staticmethod
    def localtime():
        now = DBconnection.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        print(f"current time is {now}")

    @classmethod
    def change_db_name(cls, db_name):
        cls.db = db_name


my_sql = DBconnection("192.10.1.1", "safir", "123", 3306)
my_sql.connect()
postgres = DBconnection("192.10.1.1", "safir", "123", 5432)
postgres.change_db_name("postgres")
postgres.connect()
postgres.localtime()


