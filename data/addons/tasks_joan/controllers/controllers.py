# from odoo import http


# class TasksJoan(http.Controller):
#     @http.route('/tasks_joan/tasks_joan', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/tasks_joan/tasks_joan/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('tasks_joan.listing', {
#             'root': '/tasks_joan/tasks_joan',
#             'objects': http.request.env['tasks_joan.tasks_joan'].search([]),
#         })

#     @http.route('/tasks_joan/tasks_joan/objects/<model("tasks_joan.tasks_joan"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('tasks_joan.object', {
#             'object': obj
#         })

