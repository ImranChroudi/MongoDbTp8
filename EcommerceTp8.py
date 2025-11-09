from pymongo import MongoClient
import datetime

## | . Connectez-vous à la base ecommerceDB : 
mongoDbClient = MongoClient("mongodb://localhost:27017")
db = mongoDbClient["ecommerceDB"]
collection_clients = db["clients"]
collection_produits = db["produits"]
collection_commands = db["commandes"]


## || . Créez des fonctions permettant de :

## 1. Créez une commande
def infos_commande():
    nom_client = input("Nom du client : ")
    ajouter_produit = "oui"
    produits_commandes = []
    montant_total = 0
    while(ajouter_produit == "oui"):
        nom_produit = input("Nom du produit : ")
        produit_existe = collection_produits.find_one({"Nom" : nom_produit})
        print(produit_existe)
        if(produit_existe is None):
            print("Ce produit n'existe pas")
            continue
        quantite = int(input("Quantité : "))
        if(quantite > produit_existe["Stock"]):
            print("La quantité demandée est supérieure au stock disponible")
            continue
        montant_total += produit_existe["Prix"] * quantite
        produits_commandes.append({"Nom": produit_existe["Nom"], "PrixUnitaire" : produit_existe["Prix"] , "Quantité": quantite})
        ajouter_produit = input("Ajouter un produit ? (oui/non) : ")
        
    return {"Client" : nom_client, "Produits" : produits_commandes , "MontantTotal" : montant_total}
        
def creer_commande():
    dateNow = datetime.datetime.now()
    command_champ = infos_commande()
    collection_commands.insert_one({**command_champ , "DateCommande" : dateNow})
    print("Commande crée !")

## 2. Affichez tous les produits de la collection produits.
def afficher_produits():
    produits = collection_produits.find()
    for produit in list(produits):
        print(produit)
        

## 3. Recherchez toutes les commandes d’un client spécifique (saisi par l’utilisateur)
def chercher_commandes_par_nom():
    nom_client = input("Nom du client : ")
    commandes = list(collection_commands.find({"Client" : nom_client}))
    
    if(len(commandes) == 0):
        print("Aucune commande trouvée pour ce client")
        return
    
    for commande in list(commandes):
        print(commande)
        

## 4. Recherchez les commandes ayant le statut : livrée.
def chercher_commandes_livrees():
    commandes_livrees = collection_commands.find({"Statut" : "livrée"})
    for commande in commandes_livrees:
        print(commande["Client"],"\n",commande["Produits"],"\n",commande["MontantTotal"],"\n",commande["DateCommande"],"\n",commande["Statut"])
        
chercher_commandes_livrees()

## 5. Mettez à jour un produit choisi par son nom
def mettre_a_jour_produit():
    nom_produit = input("Nom du produit à modifier : ")
    produit_existe = collection_produits.find_one({"Nom" : nom_produit})
    if(produit_existe is None):
        print("Le produit n'existe pas")
        
    newPrix = float(input("New prix unitaire : "))
    newStock = int(input("New stock : "))
    collection_produits.update_one({"Nom" : nom_produit}, {"$set" : {"Prix" : newPrix , "Stock" : newStock}})



## 6. Ajoutez un nouveau champ disponible pour tous les produits ayant une valeur par défaut
def ajouter_champ_au_produit():
    collection_produits.update_many({}, {"$set" : {"Disponible" : True}})


## 7. Supprimez une commande en fonction du produit et du client.
def supprimer_commande():
    nom_produit = input("Nom du produit : ")
    nom_client = input("Nom du client : ")
    collection_commands.delete_one({"Client" : nom_client , "Produits.Nom" : nom_produit})



## 8. Supprimez tous les commandes d’un client donné. 
def supprimer_commandes_client(nom_client): 
    collection_commands.delete_many({"Client" : nom_client})
    print("Commandes de clint "+nom_client+" supprimées avec succès !")
    


## 9. Affichez les commandes triées par date de la commande (du plus récent au plus ancien).

def afficher_commandes_plus_anciennes():
    commandes = collection_commands.find().sort([("DateCommande", -1)])
    for commande in commandes:
        print(commande)
        

## 10. Affichez seulement les produits disponibles
def afficher_produits_disponibles():
    produits = collection_produits.find({"Disponible" : True})
    for produit in produits:
        print(produit)
                


## 11. Implémentez un menu en console permettant à l’utilisateur de : 

#### 1. Ajouter une commande 

print("1. Ajouter une commande")
print("2. Afficher les produits")
print("3. Afficher les produits disponibles")
print("4. Rechercher une commande par client")
print("5. Mettre à jour un produit")
print("6. Supprimer une commande")
print("7. Supprimer les commandes d’un client donné")
print("8. Afficher les produits disponibles")
print("9. Trier les commandes par date de la commande")
print("10. Quitter")


num = int(input("Choisissez une option : "))
while(num != 10):
    match num :
        case 1:
            creer_commande()
        case 2:
            afficher_produits()
        case 3:
            afficher_produits_disponibles()
        case 4:
            chercher_commandes_par_nom()
        case 5:
            mettre_a_jour_produit()
        case 6:
            supprimer_commande()
        case 7:
            nom_client = input("Nom du client : ")
            supprimer_commandes_client(nom_client)
        case 8:
            afficher_produits_disponibles()
        case 9:
            afficher_commandes_plus_anciennes()
        case _:
            print("Option invalide")
    num = int(input("Choisissez une option : "))


print("Connexion réussie à la base de données !")
