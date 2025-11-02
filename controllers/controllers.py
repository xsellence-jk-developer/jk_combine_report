# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request as req
from datetime import datetime, date, time, timedelta, timezone
import pytz

class Test(http.Controller):
    @http.route('/t11', auth='public')
    def t11(self, **kw):

        """
        Get patient tests with search of
        - category id
        - today
        - date between
        - patient id
        """
        # Biochemistry = 2
        category_id = 2

        today = datetime.today().strftime('%Y-%m-%d')
        lab_requests = req.env['acs.laboratory.request'].sudo().search([
            ('date', '>=', today + ' 00:00:00'),
            ('date', '<=', today + ' 23:59:59'),
            ('patient_id', '=', 1), # Rana
        ])
        print('lab_requests', lab_requests)

        patient_tests = []

        for lt in lab_requests:
            patient_test_ids = lt.patient_test_ids

            for test in patient_test_ids:
                if test.test_id.category_id.id == category_id:
                    my_test = {
                        'test': test,  # Test
                        'critearea_ids': test.critearea_ids # Parameters
                    }
                    patient_tests.append(my_test)

        print('patient_tests', patient_tests)
        """End get patient tests"""

        return "t11"

    @http.route('/t12', auth='public')
    def t12(self, **kw):
        lab_requests = req.env['acs.laboratory.request'].sudo().search([])
        print('lab_requests', lab_requests[0])
        return 't12'
