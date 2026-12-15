from odoo import models, fields, api

class Dish(models.Model):
     _name = 'kitchen_joan.dish'
     _description = 'Plato de la carta'

     name = fields.Char(string="Nombre")
     description = fields.Text(string="Descripcion")

     price = fields.Float(
          string = "Precio",
          required = True,
          help = "Precio del plato"
     )

     preparation_time = fields.Integer(
          string = "Tiempo de preparacion",
          help = "Tiempo de preparacion del plato"
     )

     available = fields.Boolean(
          string = "Disponible",
          default=True,
          help = "Disponibilidad del plato"
     )

     category_id = fields.Many2one(
          'kitchen_joan.category',
          string="Category",
          ondelete='set null',
          help="Categoria a la que pertenece este plato"
     )

     menu_ids = fields.Many2many(
          'kitchen_joan.menu',
          string="Menu",
          help="Platos del menu"
     )

     ingredient_ids = fields.Many2many(
          'kitchen_joan.ingredient',
          string="Ingredientes",
          help="Ingredientes del plato"
     )

     code = fields.Char(
          string="Código",
          compute="_compute_code",
          help="Código generado automáticamente a partir de la categoria"
     )

     price_with_vat = fields.Float(
          string="Precio con IVA",
          compute="_compute_price_with_vat"
     )

     discount = fields.Float(
         string="Descuento (%)",
         help="Introduce el porcentage del descuento"
     )

     final_price = fields.Float(
          string="Precio final",
          compute="_compute_final_price",
          store=True
     )


     #********* Campos Computados ***********
     @api.depends('category_id.name')
     def _compute_code(self):
        for dish in self:
          if not dish._origin.id:
               dish.code = False
          elif not dish.category_id:
               dish.code = "PLT_" + str(dish._origin.id)
          else:
               dish.code = dish.category_id.name[:3].upper() + "_" + str(dish._origin.id)


     def _compute_price_with_vat(self):
        for dish in self:
           dish.price_with_vat = dish.price * 1.10


     @api.depends('price', 'discount')
     def _compute_final_price(self):
        for dish in self:
           dish.final_price = dish.price * (1 - dish.discount / 100.0)

