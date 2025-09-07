# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

class EcoleEmploiDuTemps(models.Model):
    _name = 'ecole.emploi_du_temps'
    _description = 'Emploi du Temps'
    _order = 'horaire_id, classe_id, matiere_id'

    name = fields.Char(string="Nom de la session", compute='_compute_name', store=True)
    classe_id = fields.Many2one('ecole.classe', string="Classe", required=True)
    matiere_id = fields.Many2one('ecole.matiere', string="Matière", required=True)
    professeur_id = fields.Many2one('ecole.professeur', string="Professeur", required=True)
    horaire_id = fields.Many2one('ecole.horaire', string="Créneau Horaire", required=True)
    salle = fields.Char(string='Salle')

    @api.depends('classe_id', 'matiere_id', 'horaire_id', 'salle')
    def _compute_name(self):
        for rec in self:
            parts = []
            if rec.matiere_id:
                parts.append(rec.matiere_id.name)
            if rec.classe_id:
                parts.append(_("pour %s") % rec.classe_id.name)
            slot = f"({rec.horaire_id.name})" if rec.horaire_id else ""
            room = f"[{rec.salle}]" if rec.salle else ""
            rec.name = " ".join(filter(None, [" ".join(parts), slot, room])) or _("Séance")

    @api.constrains('horaire_id', 'professeur_id', 'classe_id', 'salle')
    def _check_conflits(self):
        for record in self:
            if not record.horaire_id:
                continue

            # 1) Un professeur ne peut pas avoir deux cours sur le même créneau
            domain_prof = [
                ('id', '!=', record.id),
                ('horaire_id', '=', record.horaire_id.id),
                ('professeur_id', '=', record.professeur_id.id),
            ]
            if self.search_count(domain_prof):
                raise ValidationError(_("Ce professeur a déjà un cours sur ce créneau horaire."))

            # 2) Une classe ne peut pas avoir deux cours sur le même créneau
            domain_classe = [
                ('id', '!=', record.id),
                ('horaire_id', '=', record.horaire_id.id),
                ('classe_id', '=', record.classe_id.id),
            ]
            if self.search_count(domain_classe):
                raise ValidationError(_("Cette classe a déjà un cours sur ce créneau horaire."))

            # 3) Une salle ne peut pas être utilisée par deux cours sur le même créneau
            if record.salle:
                domain_salle = [
                    ('id', '!=', record.id),
                    ('horaire_id', '=', record.horaire_id.id),
                    ('salle', '=', record.salle),
                ]
                if self.search_count(domain_salle):
                    raise ValidationError(_("La salle %s est déjà occupée sur ce créneau.") % record.salle)
