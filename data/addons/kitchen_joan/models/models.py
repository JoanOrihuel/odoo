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

class Category(models.Model):
     _name = 'kitchen_joan.category'
     _description = 'Categorias'

     name = fields.Char(string="Nombre")

     dish_ids = fields.One2many(
          'kitchen_joan.dish',
          'category_id',
          string="Platos de la categoria"
     )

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



#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

