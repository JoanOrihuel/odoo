from datetime import timedelta

from odoo import models, fields, api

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

        duration = fields.Integer(
                string="Duración (días)",
                help="Número de días que dura el sprint"
        )
        
        end_date = fields.Date(
                string = "Fecha de fin",
                compute="_compute_end_date",
                store=True,
                help = "Introduce aqui la fecha de finalizacion del sprint"
        )

        task_ids = fields.One2many(
                'tasks_joan.task',
                'sprint_id',
                string="Tareas del sprint"
        )


        #********* Campos Computados ***********

        @api.depends('start_date', 'duration')
        def _compute_end_date(self):
          for sprint in self:
            if sprint.start_date and sprint.duration > 0:
                sprint.end_date = sprint.start_date + timedelta(days=sprint.duration)
            else:
                sprint.end_date = sprint.start_date

