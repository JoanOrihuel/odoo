from odoo import models, fields, api

class Ingrediente (models.Model):
     _name = 'kitchen_joan.ingredient'
     _description = 'Ingrediente'

     name = fields.Char(string="Nombre")
     description = fields.Text(string="Descripcion")

     is_allergen = fields.Boolean(
          string = "Alergeno",
          help = "Marca si es alergeno"
     )

     dish_ids = fields.Many2many(
          'kitchen_joan.dish',
          string="Platos",
          help="Ingredientes del plato"
     )

