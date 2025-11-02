from odoo import models, fields, api, _
from datetime import datetime, timedelta, date
from pytz import timezone, UTC
import pytz
from odoo.exceptions import UserError


class CombineReport(models.AbstractModel):
    _name = 'report.jk_combine_report.combine_report'
    _description = 'Combine Report'

    def _get_report_values(self, docids, data=None):

        # Temp data
        # data = {
        #     'start_date': '2025-04-21',
        #     'end_date': '2025-04-21',
        #     'patient_id_int': 6,  # Alim
        # }

        start_date_str = data.get('start_date')
        end_date_str = data.get('end_date')
        # start_date = datetime.strptime(start_date_str, "%Y-%m-%d").date()
        # end_date = datetime.strptime(end_date_str, "%Y-%m-%d").date()

        # category_id_int = data.get('category_id_int')
        patient_id_int = data.get('patient_id_int')
        filter_by = data.get('filter_by')
        lab_request_id = data.get('lab_request_id')
        print('filter_by', filter_by)
        print('lab_request_id', type(lab_request_id))

        # lab_requests
        lab_requests = None
        if lab_request_id:
            lab_requests = self.env['acs.laboratory.request'].sudo().search([
                ('id', '=', lab_request_id),
            ])
            print('lab_request_id', lab_request_id, type(lab_request_id))
        elif patient_id_int:
            lab_requests = self.env['acs.laboratory.request'].sudo().search([
                ('date', '>=', start_date_str + ' 00:00:00'),
                ('date', '<=', end_date_str + ' 23:59:59'),
                ('patient_id', '=', patient_id_int),  # Rana
            ])
            print('patient_id_int', patient_id_int, type(patient_id_int))

        print('lab_requests', lab_requests)

        if not lab_requests:
            raise UserError(_('No lab request found'))

        # Update Resul date
        for lr in lab_requests:
            lr.result_date = fields.Datetime.now()

        # First lab request
        first_lab_request = lab_requests[0]

        """ Lab Tests """
        normal_tests = []

        # Get tests from all lab requests
        for lr in lab_requests:

            # Update Resul date
            lr.result_date = fields.Datetime.now()

            for test in lr.patient_test_ids:

                """ Lab Sample """
                lab_sample_ids = self.env['acs.patient.laboratory.sample'].sudo().search([
                    ('request_id', '=', test.request_id.id)
                ])
                lab_sample_strings = ''
                print('lab_sample_ids', lab_sample_ids)

                if len(lab_sample_ids) == 1:
                    lab_sample_strings = lab_sample_ids[0].name
                else:
                    lab_sample_strings = ', '.join(lab_sample_ids.mapped('name'))
                print('lab_sample_strings', lab_sample_strings)

                my_test = {
                    'test': test,  # Test
                    'test_code': test.test_id.code if test.test_id else None,
                    'critearea_ids': test.critearea_ids,  # Parameters,
                    'category_id': test.test_id.category_id,
                    'category_name': test.test_id.category_id.name,
                    'lab_sample_strings': lab_sample_strings,
                }
                normal_tests.append(my_test)

        # Group normal tests by category name
        filtered_tests = {}
        for test in normal_tests:
            category_name = test['category_name']
            if category_name not in filtered_tests:
                filtered_tests[category_name] = []
            filtered_tests[category_name].append(test)

        # Define the test_codes you want to isolate into 'single_page_tests'
        single_page_codes = {"CBC", "25-OHVITAMIN-D(TOTAL)"}
        filtered_tests2 = {}

        # Loop through the original filtered_tests
        for category, tests in filtered_tests.items():
            single_page_tests = []
            common_tests = []

            for test in tests:
                if test["test_code"] in single_page_codes:
                    single_page_tests.append(test)
                else:
                    if test.get('test_code') == 'HOMAIR':
                        print('HOMAIR Found ------------')
                        common_tests.insert(0, test)
                    else:
                        common_tests.append(test)

            print('common_tests', common_tests)

            # Add to the new structure
            filtered_tests2[category] = {
                "single_page_tests": single_page_tests,
                "common_tests": common_tests
            }

        if not normal_tests:
            raise UserError(_('No tests found'))

        print('filtered_tests2', filtered_tests2)
        print('---------------------------------')

        return {
            'doc_ids': docids,
            'docids': docids,
            'doc_model': 'pos.order',
            'docs': 'docs',
            'first_lab_request': first_lab_request,
            'filtered_tests': filtered_tests2,
        }

