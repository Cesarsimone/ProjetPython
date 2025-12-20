# Mon DAO de communication avec la base de donnees

#Mes Librairies
import  bcrypt
from Modele_Peche.mod_class import Users
from Modele_Peche.Ma_Connexion import get_connection, close_conn

# Fonction permettant de creer ma base de donnees
def creer_bd(cmd_ddl:str):
    conn, curseur=get_connection()
    curseur.execute("PRAGMA foreign_keys = ON;")
    curseur.execute(cmd_ddl)
    close_conn(conn)

#  **** Fonctions de Manipulatuions des Donnees par le DAO
#  Fonction de Selection de Donnees
def selectionner_data(requete: str):
    conn, curseur=get_connection()
    curseur.execute(requete)
    # Creation d'une liste de retour
    Registre=[]
    for rec in curseur:
        Registre.append( Users(rec[0], rec[1], rec[2], rec[3]))
    close_conn(conn)
    return  Registre

# Fonction d'affichage des datas
def afficher_data(resultat):
    for tmp in resultat:
        print(tmp)

#Fonction d'insertion de Datas
def inserer_data(cmd_insert:str, nom:str, email:str, password:str):
    conn, curseur = get_connection()
    curseur.execute(cmd_insert, [nom, email, password ])
    conn.commit()
    close_conn(conn)

# Mon script de Creation de mon schema de base de donnees
# Creation de la table utilisateur, Peches, Rapport
cmd_ddl= ''' create table if not exists USERS(
id integer primary key autoincrement,
nom text not null,
email text not null,
password text not null );

create table if not exists PECHES (
id integer primary key autoincrement,
description text not null,
quantite integer not null,
datepeche text not null,
especes text not null,
localisation text not null);

create table if not exists RAPPORT(
idrapport integer primary key autoincrement,
idpeches integer not null,
daterapport text not null,
quantitetotal integer not null,
qualite text not null,

Constraint fk_peches_rapport foreign key (idpeches) References PECHES (id)
);
'''
# Appel de ma Fonction de creation de mon schema de donnnees
#creer_bd(cmd_ddl)

#Insertion des donnees dans ma table User
nom= input("Saisir Votre Nom Complet : " )
email= input("Saisir votre Email : ")
password=input(" Saisir votre Password : ")

# Hashage de mon password
hashed_password = bcrypt.hashpw(
    password.encode('utf-8'),
    bcrypt.gensalt()
).decode('utf-8')

#Appel de ma requete et insertion dans ma fonction
cmd_insert=''' insert into USERS (nom, email, password ) values (?,?,?)'''
inserer_data(cmd_insert, nom, email, hashed_password)

# Visualisation et selection des elements de la table Users
requete= ''' select  id, nom, email, password from USERS'''
resultat=selectionner_data(requete)
afficher_data(resultat)






