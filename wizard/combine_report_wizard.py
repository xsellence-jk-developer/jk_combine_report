from odoo import models, fields, api, _
from odoo.exceptions import UserError


class JkCombineReportWizard(models.TransientModel):
    _name = 'jk.combine.report.wizard'
    _description = 'JK Combine Report'

    category_id = fields.Many2one('acs.laboratory.test.category')
    patient_id = fields.Many2one('hms.patient')
    start_date = fields.Date(default=fields.Date.today())
    end_date = fields.Date(default=fields.Date.today())
    filter_by = fields.Selection([
        ('lab_request', 'Lab Request'),
        ('patient', 'Patient'),
    ], default='lab_request')
    lab_request_id = fields.Many2one('acs.laboratory.request')

    def print_jk_combine_report(self):
        if not self.filter_by:
            raise UserError(_('Please select a filter method'))

        if self.filter_by == 'lab_request':
            if not self.lab_request_id:
                raise UserError(_('Please select lab request'))

        if self.filter_by == 'patient':
            if not self.start_date or not self.end_date or not self.patient_id:
                raise UserError(_('When patient start/end date and patient is required'))

        return self.env.ref('jk_combine_report.action_combine_report'
                            ).report_action(self, data={
            # 'category_id_int': self.category_id.id if self.category_id else None,
            'patient_id_int': self.patient_id.id if self.patient_id else None,
            'start_date': self.start_date,
            'end_date': self.end_date,
            'filter_by': self.filter_by,
            'lab_request_id': self.lab_request_id.id if self.lab_request_id else '',
        })
