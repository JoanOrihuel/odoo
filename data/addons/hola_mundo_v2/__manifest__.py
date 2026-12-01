# hola_mundo_v2/__manifest__.py

{
    'name': 'Hola Mundo V2',
    'version': '2.0',
    'summary': 'Módulo de ejemplo Hola Mundo V2',
    'description': 'Este módulo muestra un mensaje básico en Odoo con interfaz completa.',
    'author': 'Joan Orihuel',
    'category': 'Tools',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/ir.access.csv',
        'views/hola_view.xml',
    ],
    'installable': True,
    'application': True,
}