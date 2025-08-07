from odoo import models, fields, api


class ProjectProject(models.Model):
    _inherit = 'project.project'

    total_cost = fields.Float(string="Client Cost", compute='_compute_total_cost', store=True)
    total_employee_paid = fields.Float(string="Total Employee Expense", compute='_compute_total_employee_paid',
                                       store=True)
    total_customer_expense = fields.Float(string="Total External Expense", compute='_compute_total_customer_expense',
                                          store=True)
    profit_loss = fields.Float(string="Profit / Loss", compute='_compute_profit_loss', store=True)
    cost_ids = fields.One2many('total.amount.timesheet', 'project_id', string="Timesheets")
    analytic_line_ids = fields.One2many('account.analytic.line', 'project_id', string="Analytic Lines")
    external_expense_ids = fields.One2many('employee.expense.line', 'project_id', string="Employee Expenses")

    def _compute_total_cost(self):

        for project in self:
            total = sum(line.cost for line in project.cost_ids if line.status == 'paid')
            project.total_cost = total

    def _compute_total_employee_paid(self):
        for project in self:
            total_employee_paid = sum(abs(line.amount) for line in project.analytic_line_ids if line.amount)
            project.total_employee_paid = total_employee_paid

    def _compute_total_customer_expense(self):
        for project in self:
            total_customer_expense = sum(line.cost for line in project.external_expense_ids)
            project.total_customer_expense = total_customer_expense

    @api.depends('total_cost', 'total_employee_paid', 'total_customer_expense')
    def _compute_profit_loss(self):
        for project in self:
            project.profit_loss = project.total_cost - (project.total_employee_paid + project.total_customer_expense)

    def read(self, fields=None, load='_classic_read'):
        res = super(ProjectProject, self).read(fields, load)
        for record in self:
            record._compute_total_cost()
            record._compute_total_employee_paid()
            record._compute_total_customer_expense()
        return res


class AccountAnalytics(models.Model):
    _inherit = 'account.analytic.line'

    project_id = fields.Many2one("project.project", string="Project")
    employee_id = fields.Many2one("hr.employee", string="Employee")
