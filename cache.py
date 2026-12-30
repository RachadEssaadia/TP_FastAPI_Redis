"""Tout ce qui parle à Redis : exercices 2, 3 et 5."""
import json
import redis
import base

# Redis du TP : conteneur Docker redis_tp exposé sur le port hôte 6380.
r = redis.Redis(host="127.0.0.1", port=6380, decode_responses=True)

DUREE = 60


def garder_copie(cle, produits):
    """Sérialise la liste et la conserve dans Redis pendant DUREE secondes."""
    texte = json.dumps(produits, ensure_ascii=False)
    r.set(cle, texte, ex=DUREE)


def lire_copie(cle):
    """Renvoie None si la clé est absente, sinon la liste désérialisée."""
    texte = r.get(cle)
    if texte is None:
        return None
    return json.loads(texte)


def lire_avec_redis(categorie):
    """Cherche d'abord dans Redis, puis dans SQLite en cas d'absence."""
    cle = "produits:" + categorie
    produits = lire_copie(cle)
    if produits is not None:
        return produits, "redis"

    produits = base.lire_produits(categorie)
    garder_copie(cle, produits)
    return produits, "base"


def supprimer_copies(categorie):
    """Invalide la liste globale et celle de la catégorie modifiée."""
    r.delete("produits:toutes", "produits:" + categorie)
