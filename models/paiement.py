# -*- coding: utf-8 -*-
from odoo import models, fields

class EcolePaiement(models.Model):
    _name = 'ecole.paiement'
    _description = 'Gestion des paiements de frais de scolarite'

    name = fields.Char(string='Reference Paiement', required=True)
    etudiant_id = fields.Many2one('ecole.etudiant', string='Etudiant', required=True)
    date_paiement = fields.Date(string='Date de Paiement', required=True, default=fields.Date.today)
    montant = fields.Float(string='Montant Paye', required=True)
    etat_paiement = fields.Selection([
        ('paye', 'Payé'),
        ('en_attente', 'En attente'),
        ('en_retard', 'En retard'),
    ], string='Etat', default='en_attente')
    description = fields.Text(string='Description')

    def name_get(self):
        result = []
        for rec in self:
            name = f"{rec.etudiant_id.name} - {rec.date_paiement} ({rec.montant} FCFA)"
            result.append((rec.id, name))
        return result