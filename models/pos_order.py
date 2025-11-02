from odoo import models, fields, api, _
from pytz import timezone, UTC


# class PosOrder(models.Model):
#     _name = 'pos.order'  # pos.order
#     _description = 'POS Order'
#     _inherit = ['mail.thread', 'mail.activity.mixin']
#     _order = 'id desc'
#     _rec_name = 'name'
#     # _check_company_auto = True
#
#     name = fields.Char(string='Order Ref', required=True, readonly=True, copy=False, default='/')
#     date_order = fields.Datetime(string='Datetime', index=True, default=fields.Datetime.now) # , readonly=True
#     date = fields.Date(help='Date when order create', default=fields.Date.context_today)
