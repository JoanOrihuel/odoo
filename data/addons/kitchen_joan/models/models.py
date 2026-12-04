from odoo import models, fields, api


class Dish(models.Model):
     _name = 'kitchen_joan.dish'
     _description = 'Plato de la carta'

     name = fields.Char(string="Nombre")
     description = fields.Text(string="Descripcion")
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

