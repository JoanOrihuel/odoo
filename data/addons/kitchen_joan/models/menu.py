from odoo import models, fields, api

class Menu(models.Model):
     _name = 'kitchen_joan.menu'
     _description = 'Menu'

     name = fields.Char(string="Nombre")
     description = fields.Text(string="Descripcion")

     menu_type = fields.Selection(
          string = "Tipo de menu",
          selection=[
          ('daily', 'Diario'),
          ('weekend', 'Fin de semana'),
          ('tasting', 'Desgustacion'),
          ],
          help="Seleccion del tipo de menu"
     )

     start_date = fields.Date(
          string = "Fecha de inicio",
          required = True,
          help = "Introduce aqui la fecha de inicio"
     )

     end_date = fields.Date(
          string = "Fecha de fin",
          help = "Introduce aqui la fecha de finalizacion"
     )

     is_active = fields.Boolean(
          string = "Activado",
          help = "Marca si esta activado el menu"
     )

     dish_ids = fields.Many2many(
          'kitchen_joan.dish',
          string="Platos",
          help="Platos del menu"
     )

     total_price = fields.Float(
          string="Precio total",
          compute="_compute_total_price",
          store=True
     )


     #********* Campos Computados ***********
     @api.depends('dish_ids.final_price')
     def _compute_total_price(self):
        for menu in self:
           prices = menu.dish_ids.mapped('final_price')
           menu.total_price = sum(prices)

