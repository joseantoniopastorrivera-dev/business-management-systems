# -*- coding: utf-8 -*-
{
    'name': "Gestión de garajes",

    'summary': "Gestión de colecciones de coches en aparcamientos",

    'description': """
        Este es un módulo de pruebas que trata acerca de cómo construir 
        un módulo en Odoo17
    """,

    'author': "Mario",
    'website': "https://site.educa.madrid.org/ies.alonsodeavellan.alcala/",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/17.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Administration',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/garaje_security.xml',
        'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',
        'reports/garaje_aparcamiento_report.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
    # indicamos que es una aplicación
    'application': True,
}

