
"""Gestion du cache Redis : local avec Docker, distant avec Upstash."""
import os
import json
import redis
import base

DUREE = 60

# Sur Vercel : connexion HTTP à Upstash.
# En local : connexion à Redis Docker.
if os.getenv("UPSTASH_REDIS_REST_URL") and os.getenv("UPSTASH_REDIS_REST_TOKEN"):
    from upstash_redis import Redis as UpstashRedis

    r = UpstashRedis.from_env()
else:
    r = redis.Redis(
        host="127.0.0.1",
        port=6380,
        decode_responses=True
    )


def garder_copie(cle, produits):
    texte = json.dumps(produits, ensure_ascii=False)
    r.set(cle, texte, ex=DUREE)


def lire_copie(cle):
    texte = r.get(cle)
    if texte is None:
        return None
    return json.loads(texte)


def lire_avec_redis(categorie):
    cle = "produits:" + categorie
    produits = lire_copie(cle)

    if produits is not None:
        return produits, "redis"

    produits = base.lire_produits(categorie)
    garder_copie(cle, produits)
    return produits, "base"


def supprimer_copies(categorie):
    r.delete("produits:toutes", "produits:" + categorie)
