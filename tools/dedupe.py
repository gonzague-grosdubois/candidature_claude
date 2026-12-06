#!/usr/bin/env python3
"""Vérifie qu'une offre n'a pas déjà été postulée avant de préparer CV/lettre.
Usage : python3 dedupe.py <tracker.xlsx> "<entreprise>" "<mot du titre ou référence>" [...]
Cherche dans Candidatures (B entreprise, C intitulé, F lien, G référence) ; affiche les lignes qui matchent."""
import sys, re, openpyxl
xlsx, company, *keys = sys.argv[1:]
ws = openpyxl.load_workbook(xlsx, read_only=True)['Candidatures']
c = company.lower()[:6]
for i, r in enumerate(ws.iter_rows(max_col=14, values_only=True), 1):
    if i == 1 or not r[1]:
        continue
    blob = ' '.join(str(x) for x in (r[2], r[5], r[6]) if x).lower()
    if c in str(r[1]).lower() and any(k.lower() in blob for k in keys):
        print(f'DOUBLON ? ligne {i} | {r[1]} | {r[2]} | {r[6]} | {r[10]}')
