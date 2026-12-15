from datetime import timedelta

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

        code = fields.Char(
                string="Código",
                compute="_compute_code",
                help="Código generado automáticamente a partir del sprint"
        )


        #********* Campos Computados ***********

        @api.depends('sprint_id.name')
        def _compute_code(self):
           for task in self:
              if not task._origin.id:
                 task.code = False
              elif not task.sprint_id:
                 task.code = "TSK_" + str(task._origin.id)
              else:
                 task.code = task.sprint_id.name.upper() + "_" + str(task._origin.id)



