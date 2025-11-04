{
    'name': 'Project Profit & Loss Tracker',
    'version': '19.0.1',
    'summary': """
     Provides real-time profit and loss analysis for projects by tracking revenue, timesheet costs, and external expenses, offering detailed financial insights through list, tree, and form views to support informed decision-making.
        """,
    'description': """
    ✔ Project Profit/Loss Tracker: A comprehensive tool for real-time financial monitoring of your projects.  
    ✔ Manage Client Costs, Employee Timesheet Expenses, and Other External Costs.  
    ✔ Instantly View Project-Wise Profit or Loss Status in List, Tree, and Form Views.  
    ✔ Helps Management Make Quick and Accurate Financial Decisions.  
    ✔ Seamlessly Integrated with Odoo Projects, Accounting, and Timesheets.  
        """,
    'category': 'Project',
    'sequence': 1,
    'author': 'Namah Softech Private Limited',
    'website': 'https://www.namahsoftech.com/',
    'license': 'OPL-1',
    'price': 19.99,
    'currency': 'USD',
    'support': 'support@namahsoftech.com',
    'contributors': ['Rutik Patil'],
    'depends': ['base', 'project', 'account'],
    'data': [
        'security/ir.model.access.csv',
        'security/project_seen.xml',
        'views/project_project.xml',
        'views/employee_expense.xml',
    ],
    'images': ['static/description/img/banner.png'],

    'installable': True,
    'auto_install': False,
    'application': False,
}
