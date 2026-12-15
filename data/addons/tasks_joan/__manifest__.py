{
    'name': "Tareas joan",

    'summary': "Gestion de tareas Joan",

    'description': """
    Gestión de proyectos de desarrollo
    """,

    'author': "Joan Orihuel",
    'website': "https://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/20.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Tools',
    'version': '0.1',
    'license': 'LGPL-3',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
    'security/ir.access.csv',
    'views/task_views.xml',
    'views/sprint_views.xml',
    'views/technology_views.xml',
    'views/menus.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
    'application': True,
    'sequence': '-1',
}

