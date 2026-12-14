from odoo import models, fields, api

class Task(models.Model):
        _name = 'tasks_joan.task'
        _description = 'Tareas de desarrollo'
        
        name = fields.Char(string="Nombre")
        description = fields.Text(string="Descripcion")

        start_date = fields.Date(
                string = "Fecha de inicio",
                required = True,
                help = "Introduce aqui la fecha de inicio de la tarea"
        )

        end_date = fields.Date(
                string = "Fecha de fin",
                help = "Introduce aqui la fecha de finalizacion de la tarea"
        )

        is_done = fields.Boolean(
                string = "Finalizado",
                help = "Marca si esta finalizada la tarea"
        )

        priority = fields.Selection(
                string = "Prioridad",
                selection=[
                ('low', 'Baja'),
                ('medium', 'Media'),
                ('high', 'Alta'),
                ],
                help="Prioridad de la tarea"
        )

        sprint_id = fields.Many2one(
                'tasks_joan.sprint',
                 string="Sprint",
                ondelete='set null',
                help="Sprint al que pertenece esta tarea"
        )

        technology_ids = fields.Many2many(
                'tasks_joan.technology',
                string="Tecnologías",
                help="Tecnologías que se usan en esta tarea"
        )


class Sprint(models.Model):
        _name = 'tasks_joan.sprint'
        _description = 'Sprints del proyecto'
        
        name = fields.Char(string="Nombre")
        description = fields.Text(string="Descripcion")

        start_date = fields.Date(
                string = "Fecha de inicio",
                required = True,
                help = "Introduce aqui la fecha de inicio del sprint"
        )
        
        end_date = fields.Date(
                string = "Fecha de fin",
                help = "Introduce aqui la fecha de finalizacion del sprint"
        )

        task_ids = fields.One2many(
                'tasks_joan.task',
                'sprint_id',
                string="Tareas del sprint"
        )



class Technology(models.Model):
    _name = 'tasks_joan.technology'
    _description = 'Tecnología'

    name = fields.Char(
        string="Nombre",
        required=True,
        help="Nombre de la tecnología")

    description = fields.Text(
        string="Descripción",
        help="Breve descripción de la tecnología")

    image = fields.Image(
        string="Logo",
        max_width=256,
        max_height=256,
        help="Logo de la tecnología")

    task_ids = fields.Many2many(
        'tasks_joan.task',
        string="Tareas",
        help="Tareas en las que se usa esta tecnología")




        
#        @api.depends('value')
 #       def _value_pc(self):
  #              for record in self:
   #                     record.value2 = float(record.value) / 100

