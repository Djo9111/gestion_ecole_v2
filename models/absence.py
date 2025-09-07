# -*- coding: utf-8 -*-
from odoo import models, fields

class EcoleAbsence(models.Model):
    _name = 'ecole.absence'
    _description = 'Gestion des Absences'

    etudiant_id = fields.Many2one('ecole.etudiant', string='Étudiant', required=True)
    matiere_id = fields.Many2one('ecole.matiere', string='Matière', required=True)
    date_absence = fields.Date(string='Date de l\'absence', required=True)
    justifie = fields.Boolean(string='Absence justifiée')
    commentaire = fields.Text(string='Commentaires')
