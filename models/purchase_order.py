from odoo import models, fields, api


class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    # who login user requester
    requested_by = fields.Many2one(
        'res.users',
        string='Requester (User)',
        default=lambda self: self.env.user,
        readonly=True
    )

    # employee requester
    requester_id = fields.Many2one(
        'hr.employee',
        string="Requester (Employee)"
    )

    # business
    holding_business_id = fields.Many2one(
        'res.company',
        string='Holding Business',
        default=lambda self: self.env.company
    )

    # GA remark
    remark = fields.Text(string='Remark')

    # approval photo
    management_approval_image = fields.Binary(
        string='Management Approval Photo',
        attachment=True
    )

    # GA state (future workflow)
    ga_state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ], string="GA Status", default='draft', tracking=True)

    # request date
    request_date = fields.Date(
        string="Request Date",
        default=fields.Date.context_today
    )

    # total
    total_purchase_amount = fields.Monetary(
        string="Total Amount",
        compute="_compute_total_purchase_amount",
        store=True,
        currency_field='currency_id'
    )

    @api.depends('order_line.price_total')
    def _compute_total_purchase_amount(self):
        for order in self:
            order.total_purchase_amount = sum(
                line.price_total for line in order.order_line
            )
