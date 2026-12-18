import logging

from odoo import models, fields, api
from odoo import api, fields, models
from odoo.exceptions import ValidationError

_logger = logging.getLogger(__name__)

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
          default=fields.Datetime.now,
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

     user_id = fields.Many2one(
          'res.users',
          string="Responsable",
          default=lambda self: self.env.user,
          help="Persona responsable del menú"
     )


     #********* Campos Computados ***********
     @api.depends('dish_ids.final_price')
     def _compute_total_price(self):
        for menu in self:
           prices = menu.dish_ids.mapped('final_price')
           menu.total_price = sum(prices)


     @api.constrains('start_date', 'end_date')
     def _check_dates(self):
        for menu in self:
            if menu.end_date and menu.end_date < menu.start_date:
                raise ValidationError("La fecha de fin no puede ser anterior a la fecha de inicio.")


     @api.constrains('is_active', 'dish_ids')
     def _check_dishes(self):
        for menu in self:
            if menu.is_active and not menu.dish_ids:
                raise ValidationError("Un menú activo debe tener al menos un plato.")