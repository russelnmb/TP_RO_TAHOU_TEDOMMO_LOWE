# -*- coding: utf-8 -*-
"""
Created on Fri Oct 31 09:52:34 2025

@author: Russel NEMBOT
"""


import random
import csv
from collections import deque
import heapq

# PARTIE 1

print("PREMIERE TÂCHE")

# Initialisation du graphe vide
graphe = {}

# Lecture du fichier contacts.csv
with open("contacts.csv", newline="") as f:
    reader = csv.reader(f)
    for row in reader:
        i = int(row[0])
        j = int(row[1])
        w = int(row[2])

        # Ajouter les sommets s'ils n'existent pas encore
        if i not in graphe:
            graphe[i] = {}
        if j not in graphe:
            graphe[j] = {}

        # Ajouter l'arête
        graphe[i][j] = w
        graphe[j][i] = w  # graphe non orienté

print("Graphe chargé depuis contacts.csv avec", len(graphe), "sommets.")

# 1. Calcul des degrés et distribution
degres = {s: len(voisins) for s, voisins in graphe.items()}
dist_deg = {}
for d in degres.values():
    dist_deg[d] = dist_deg.get(d, 0) + 1

print("\nDistribution des degrés :")
for k, v in sorted(dist_deg.items()):
    print(f"  Degré {k} -> {v} sommets")

# 2. Top 5 sommets par degré
top_deg = sorted(degres.items(), key=lambda x: x[1], reverse=True)[:5]
print("\nTop 5 sommets par degré :")
for s, d in top_deg:
    print(f"  Sommet {s} : {d}")

# 3. Calcul de la proximité (somme des distances)
# On utilise Dijkstra simplifié
import heapq

def dijkstra(start):
    dist = {i: float("inf") for i in graphe}
    dist[start] = 0
    tas = [(0, start)]
    while tas:
        d, u = heapq.heappop(tas)
        if d > dist[u]:
            continue
        for v, w in graphe[u].items():
            if dist[v] > d + w:
                dist[v] = d + w
                heapq.heappush(tas, (dist[v], v))
    return dist

prox = {}
for s in graphe:
    d = dijkstra(s)
    prox[s] = sum(d.values())

print("\nProximité calculée pour tous les sommets.")

# 4. Top 5 par proximité
top_prox = sorted(prox.items(), key=lambda x: x[1])[:5]
print("\nTop 5 sommets avec la plus petite somme de distances :")
for s, p in top_prox:
    print(f"  Sommet {s} : {p:.2f}")

# 5. Propagation depuis le sommet de plus haut degré (5 jours)
def bfs_depart(start, jours):
    q = deque([(start, 0)])
    vus = {start}
    while q:
        u, j = q.popleft()
        if j < jours:
            for v in graphe[u]:
                if v not in vus:
                    vus.add(v)
                    q.append((v, j + 1))
    return vus

depart1 = top_deg[0][0]
atteints5 = bfs_depart(depart1, 5)
print(f"\nDepuis le sommet {depart1} (haut degré), atteints en 5 jours :", len(atteints5))

# 6. Propagation depuis sommet de plus faible proximité (7 jours)
depart2 = top_prox[0][0]
atteints7 = bfs_depart(depart2, 7)
print(f"Depuis le sommet {depart2} (faible proximité), atteints en 7 jours :", len(atteints7))

# Suppression des 10 sommets (top 5 degré + top 5 proximité)
a_supprimer = list({* [s for s, _ in top_deg], * [s for s, _ in top_prox]})
if len(a_supprimer) < 10:
    for s, _ in sorted(degres.items(), key=lambda x: x[1], reverse=True):
        if len(a_supprimer) >= 10:
            break
        if s not in a_supprimer:
            a_supprimer.append(s)

print("\nSommets supprimés :", a_supprimer)

# Nouveau graphe sans ces sommets
nouveau = {}
for i in graphe:
    if i not in a_supprimer:
        nouveau[i] = {v: w for v, w in graphe[i].items() if v not in a_supprimer}

# Sauvegarde
with open("contacts_removed.csv", "w", newline="") as f:
    e = csv.writer(f)
    for i in nouveau:
        for j, w in nouveau[i].items():
            if i < j:
                e.writerow([i, j, w])

print("\nFichier contacts_removed.csv créé avec succès !\n")


# PARTIE 2

print("DEUXIEME TÂCHE")

# Charger le nouveau graphe
g = {}
with open("contacts_removed.csv", newline="") as f:
    r = csv.reader(f)
    for i, j, w in r:
        i, j, w = int(i), int(j), int(w)
        if i not in g:
            g[i] = {}
        if j not in g:
            g[j] = {}
        g[i][j] = w
        g[j][i] = w

print("Graphe chargé avec", len(g), "sommets.")

# Fonctions utiles
def bfs(start, jours):
    vus = {start}
    q = deque([(start, 0)])
    while q:
        u, j = q.popleft()
        if j < jours:
            for v in g.get(u, {}):
                if v not in vus:
                    vus.add(v)
                    q.append((v, j + 1))
    return vus

def dijkstra(start):
    dist = {v: float("inf") for v in g}
    dist[start] = 0
    tas = [(0, start)]
    while tas:
        d, u = heapq.heappop(tas)
        if d > dist[u]:
            continue
        for v, w in g[u].items():
            if dist[v] > d + w:
                dist[v] = d + w
                heapq.heappush(tas, (dist[v], v))
    return dist

# 1. Plus haut degré
deg = {s: len(v) for s, v in g.items()}
haut_deg = max(deg, key=deg.get)
atteints4 = bfs(haut_deg, 4)
print(f"\n1) Depuis sommet {haut_deg} (haut degré), atteints en 4 jours :", len(atteints4))

# 2. Plus faible proximité
prox = {}
for s in g:
    d = dijkstra(s)
    prox[s] = sum(d.values())

faible_prox = min(prox, key=prox.get)
atteints3 = bfs(faible_prox, 3)
print(f"2) Depuis sommet {faible_prox} (faible proximité), atteints en 3 jours :", len(atteints3))