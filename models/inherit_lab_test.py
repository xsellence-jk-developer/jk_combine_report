from odoo import models, fields, api, _


class laboratoryTestIn(models.Model):
    _inherit = 'patient.laboratory.test'

    @api.model_create_multi
    def create(self, vals_list):
        # for vals in vals_list:
        #     print('vals', vals)
        #     if vals.get('name', _("New")) == _("New"):
        #         seq_date = None
        #         if vals.get('date_requested'):
        #             seq_date = fields.Datetime.context_timestamp(self, fields.Datetime.to_datetime(vals['date_requested']))
        #         vals['name'] = self.env['ir.sequence'].with_company(vals.get('company_id')).next_by_code('patient.laboratory.test', sequence_date=seq_date) or _("New")
        res = super().create(vals_list)
        for record in res:
            # record.unique_code = uuid.uuid4()
            # record._subscribe_physician()
            record.date_analysis = record.request_id.date if record.request_id else None
        return res
