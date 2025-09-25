from database import Database

class UserManager:
    def __init__(self):
        self.db = Database()
        self.current_user = None

    # CREATE
    def register(self, username, password):
        try:
            self.db.cursor.execute("INSERT INTO usuarios (username, password) VALUES (%s, md5(%s))",
                                 (username, password))
            self.db.connection.commit()
            return True
        except Exception as e:
            print(f"Erro ao registrar: {e}")
            return False

    # LOGIN
    def login(self, username, password):
        try:
            self.db.cursor.execute("SELECT * FROM usuarios WHERE username = %s AND password = md5(%s)", 
                                 (username, password))
            user = self.db.cursor.fetchone()
            if user:
                self.current_user = {"idusuarios": user[0], "username": user[1]}
                return True
            return False
        except Exception as e:
            print(f"Erro ao logar: {e}")
            return False

    # UPDATE PASSWORD
    def change_password(self, new_password):
        if not self.current_user:
            return False
        try:
            self.db.cursor.execute("UPDATE usuarios SET password = md5(%s) WHERE idusuarios = %s",
                                 (new_password, self.current_user["idusuarios"]))
            self.db.connection.commit()
            return True
        except Exception as e:
            print(f"Erro ao trocar a sua senha: {e}")
            return False
        
    # UPDATE USERNAME
    def change_username(self, new_username):
        if not self.current_user:
            return False
        try:
            self.db.cursor.execute("UPDATE usuarios SET username = %s WHERE idusuarios = %s",
                                 (new_username, self.current_user["idusuarios"]))
            self.db.connection.commit()
            self.current_user["username"] = new_username
            return True
        except Exception as e:
            print(f"Erro ao trocar o seu username: {e}")
            return False

    # GET CURRENT USER
    def get_current_user(self):
        return self.current_user

    # LOGOUT
    def logout(self):
        self.current_user = None
        return True

    def close(self):
        self.db.close()