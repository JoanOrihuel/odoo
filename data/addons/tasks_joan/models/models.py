from odoo import models, fields, api

class Task(models.Model):
        _name = 'tasks_joan.task'
        _description = 'Tareas de desarrollo'
        
        name = fields.Char(string="Nombre")
        description = fields.Text(string="Descripcion")
        
#        @api.depends('value')
 #       def _value_pc(self):
  #              for record in self:
   #                     record.value2 = float(record.value) / 100

