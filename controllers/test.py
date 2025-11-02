# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo import http
from odoo.http import request as req
from datetime import datetime, date, time, timedelta, timezone
from odoo.exceptions import UserError
import pytz


class TestCombineAll(http.Controller):
    @http.route('/combine/all', auth='public')
    def combine_all(self, **kw):

        # Global variables
        error = False

        # Temp data
        data = {
            'start_date': '2025-04-21',
            'end_date': '2025-04-21',
            'patient_id_int': 6, # Alim
        }

        # Inputs
        start_date_str = data.get('start_date')
        end_date_str = data.get('end_date')
        start_date = datetime.strptime(start_date_str, "%Y-%m-%d").date()
        end_date = datetime.strptime(end_date_str, "%Y-%m-%d").date()

        category_id_int = data.get('category_id_int')
        patient_id_int = data.get('patient_id_int')

        # print('start_date', start_date)
        # print('end_date', end_date)
        # print('category_id_int', category_id_int)
        # print('patient_id_int', patient_id_int)

        # lab_requests
        lab_requests = req.env['acs.laboratory.request'].sudo().search([
            ('date', '>=', start_date_str + ' 00:00:00'),
            ('date', '<=', end_date_str + ' 23:59:59'),
            ('patient_id', '=', patient_id_int),  # Rana
        ])

        if not lab_requests:
            raise UserError(_('No lab request found'))

        # First lab request
        first_lab_request = lab_requests[0]

        """ Lab Tests """
        normal_tests = []

        # Get tests from all lab requests
        for lr in lab_requests:

            for test in lr.patient_test_ids:

                # if test.test_id.code == 'CBC':
                #     my_test = {
                #         'test': test,  # Test
                #         'critearea_ids': test.critearea_ids,  # Parameters,
                #         'category_id': test.test_id.category_id,
                #         'category_name': test.test_id.category_id.name
                #     }
                #     cvc_tests.append(my_test)
                #
                # elif test.test_id.code == '25-OHVITAMIN-D(TOTAL)':
                #     my_test = {
                #         'test': test,  # Test
                #         'critearea_ids': test.critearea_ids,  # Parameters,
                #         'category_id': test.test_id.category_id,
                #         'category_name': test.test_id.category_id.name
                #     }
                #     vitamin_d_tests.append(my_test)
                #
                # else:

                # Normal tests
                my_test = {
                    'test': test,  # Test
                    'test_code': test.test_id.code if test.test_id else None,
                    'critearea_ids': test.critearea_ids,  # Parameters,
                    'category_id': test.test_id.category_id,
                    'category_name': test.test_id.category_id.name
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
                    common_tests.append(test)

            # Add to the new structure
            filtered_tests2[category] = {
                "single_page_tests": single_page_tests,
                "common_tests": common_tests
            }

        print('filtered_tests2', filtered_tests2)


        # if normal_tests:
        #     raise UserError(_('No tests found'))

        print('normal_tests', normal_tests)
        print('filtered_tests', filtered_tests)
        print('---------------------------------')

        return req.render('jk_combine_report.combine_web', {
            'cvc_tests': None,
            'vitamin_d_tests': None,
            'normal_tests': normal_tests,
            'filtered_tests': filtered_tests,
        })
