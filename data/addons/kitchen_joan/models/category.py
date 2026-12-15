from odoo import models, fields, api

class Category(models.Model):
     _name = 'kitchen_joan.category'
     _description = 'Categorias'

     name = fields.Char(string="Nombre")

     dish_ids = fields.One2many(
          'kitchen_joan.dish',
          'category_id',
          string="Platos de la categoria"
     )

