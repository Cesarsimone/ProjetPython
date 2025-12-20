import  sqlite3
# Fonction  permettant d'obtenir ma connexion a ma BD
def get_connection():
    conn=sqlite3.connect("Mapeche_bd")
    curseur=conn.cursor()
    return  conn, curseur

#Fonction permettant de creer ma base de donnees
def close_conn(conn):
    conn.close()