# -*- coding: utf-8 -*-
{
    'name': "JK Combine Report",

    'summary': """
        JK Combine Report""",

    'description': """
        JK Combine Report
    """,

    'author': "Abdur Razzak",
    'website': "http://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/master/odoo/addons/base/module/module_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base', 'mail', 'acs_laboratory', 'jk_lab_reports'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        # 'security/pos_security.xml',

        # Report
        'wizard/combine_report_wizard.xml',
        'report/combine_report.xml',

        # Test Templates
        'templates/combine_web.xml',

        'views/menu.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}
