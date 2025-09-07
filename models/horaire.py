# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

def _float_to_hm(val):
    # 13.5 -> "13:30"
    h = int(val)
    m = int(round((val - h) * 60))
    return f"{h:02d}:{m:02d}"

class EcoleHoraire(models.Model):
    _name = 'ecole.horaire'
    _description = 'Créneaux Horaires'
    _order = 'jour, heure_debut'

    name = fields.Char(string="Nom du créneau", compute='_compute_name', store=True)
    jour = fields.Selection([
        ('lundi', 'Lundi'),
        ('mardi', 'Mardi'),
        ('mercredi', 'Mercredi'),
        ('jeudi', 'Jeudi'),
        ('vendredi', 'Vendredi'),
        ('samedi', 'Samedi'),
        ('dimanche', 'Dimanche'),
    ], string="Jour", required=True, default='lundi')

    # Heures au format décimal (ex: 8.0 = 08:00, 13.5 = 13:30)
    heure_debut = fields.Float(string="Heure de début", required=True, help="Format décimal (13.5 = 13h30)")
    heure_fin = fields.Float(string="Heure de fin", required=True, help="Format décimal (15.0 = 15h00)")

    _sql_constraints = [
        ('duree_positive', 'CHECK(heure_fin > heure_debut)', 'La durée du créneau doit être positive.'),
        ('heure_debut_minmax', 'CHECK(heure_debut >= 0 AND heure_debut < 24)', 'Heure de début invalide.'),
        ('heure_fin_minmax', 'CHECK(heure_fin > 0 AND heure_fin <= 24)', 'Heure de fin invalide.'),
    ]

    @api.depends('jour', 'heure_debut', 'heure_fin')
    def _compute_name(self):
        for rec in self:
            if rec.jour and rec.heure_debut is not None and rec.heure_fin is not None:
                rec.name = f"{rec.jour.capitalize()} { _float_to_hm(rec.heure_debut) } - { _float_to_hm(rec.heure_fin) }"
            else:
                rec.name = _("Créneau")
