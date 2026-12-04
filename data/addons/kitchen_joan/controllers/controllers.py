# from odoo import http


# class KitchenJoan(http.Controller):
#     @http.route('/kitchen_joan/kitchen_joan', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/kitchen_joan/kitchen_joan/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('kitchen_joan.listing', {
#             'root': '/kitchen_joan/kitchen_joan',
#             'objects': http.request.env['kitchen_joan.kitchen_joan'].search([]),
#         })

#     @http.route('/kitchen_joan/kitchen_joan/objects/<model("kitchen_joan.kitchen_joan"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('kitchen_joan.object', {
#             'object': obj
#         })

