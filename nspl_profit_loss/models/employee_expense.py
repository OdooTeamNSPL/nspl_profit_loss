from odoo import models, fields, api


class ExternalExpenseLine(models.Model):
    _name = 'employee.expense.line'
    _description = 'Employee Expense Line'

    description = fields.Text(string="Description")
    date = fields.Datetime(string="Date", default=fields.Datetime.now)
    cost = fields.Float(string="Amount")
    status = fields.Selection([
        ('paid', 'Paid'),
        ('unpaid', 'Unpaid')
    ], default="unpaid")
    project_id = fields.Many2one('project.project', string="Project")
    user_id = fields.Many2one('res.users', string="Created By", default=lambda self: self.env.user, readonly=True)


class TotalAmountTimesheet(models.Model):

    _name = 'total.amount.timesheet'
    _description = 'Total Amount From Timesheet'

    cost = fields.Float(string="Amount")
    description = fields.Text(string="Description")
    date = fields.Datetime(string="Date", default=fields.Datetime.now)
    status = fields.Selection([
        ('paid', 'Paid'),
        ('unpaid', 'Unpaid')], default="unpaid")
    project_id = fields.Many2one('project.project', string="Project")
    user_id = fields.Many2one('res.users', string="Created By", default=lambda self: self.env.user, readonly=True)
