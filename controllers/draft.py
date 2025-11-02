cvc_tests = [
    {
        "test": patient.laboratory.test(
            34,
        ),
        "critearea_ids": lab.test.critearea(204, 205, 206, 207, 208, 209, 210, 211),
        "category_id": acs.laboratory.test.category(
            1,
        ),
        "category_name": "Hematology",
    }
]
vitamin_d_tests = [
    {
        "test": patient.laboratory.test(
            35,
        ),
        "critearea_ids": lab.test.critearea(
            212,
        ),
        "category_id": acs.laboratory.test.category(
            4,
        ),
        "category_name": "Immunology",
    }
]
normal_tests = [
    {
        "test": patient.laboratory.test(
            33,
        ),
        "critearea_ids": lab.test.critearea(
            193, 194, 195, 196, 197, 198, 199, 200, 201, 202, 203
        ),
        "category_id": acs.laboratory.test.category(
            1,
        ),
        "category_name": "Hematology",
    }
]

# -----------------------------
filtered_tests = {
    "Immunology": [
        {
            "test": patient.laboratory.test(
                42,
            ),
            "test_code": "25-OHVITAMIN-D(TOTAL)",
            "critearea_ids": lab.test.critearea(
                262,
            ),
            "category_id": acs.laboratory.test.category(
                4,
            ),
            "category_name": "Immunology",
        }
    ],
    "Biochemistry": [
        {
            "test": patient.laboratory.test(
                41,
            ),
            "test_code": False,
            "critearea_ids": lab.test.critearea(259, 260, 261),
            "category_id": acs.laboratory.test.category(
                2,
            ),
            "category_name": "Biochemistry",
        }
    ],
    "Hematology": [
        {
            "test": patient.laboratory.test(
                40,
            ),
            "test_code": "CBC",
            "critearea_ids": lab.test.critearea(
                249, 250, 251, 252, 253, 254, 255, 256, 257, 258
            ),
            "category_id": acs.laboratory.test.category(
                1,
            ),
            "category_name": "Hematology",
        },
        {
            "test": patient.laboratory.test(
                39,
            ),
            "test_code": "LIPID F",
            "critearea_ids": lab.test.critearea(
                239, 240, 241, 242, 243, 244, 245, 246, 247, 248
            ),
            "category_id": acs.laboratory.test.category(
                1,
            ),
            "category_name": "Hematology",
        },
    ],
}

separate
which
test_code
'CBC' or '25-OHVITAMIN-D(TOTAL)'
like

filtered_tests2 = {
    "Immunology":
        {
            'single_page_tests': [
                {
                    "test": patient.laboratory.test(
                        42,
                    ),
                    "test_code": "25-OHVITAMIN-D(TOTAL)",
                    "critearea_ids": lab.test.critearea(
                        262,
                    ),
                    "category_id": acs.laboratory.test.category(
                        4,
                    ),
                    "category_name": "Immunology",
                }
            ],
            'common_tests': []
        },
    "Biochemistry": [
        {
            "test": patient.laboratory.test(
                41,
            ),
            "test_code": False,
            "critearea_ids": lab.test.critearea(259, 260, 261),
            "category_id": acs.laboratory.test.category(
                2,
            ),
            "category_name": "Biochemistry",
        }
    ],
    "Hematology": [
        {
            "test": patient.laboratory.test(
                40,
            ),
            "test_code": "CBC",
            "critearea_ids": lab.test.critearea(
                249, 250, 251, 252, 253, 254, 255, 256, 257, 258
            ),
            "category_id": acs.laboratory.test.category(
                1,
            ),
            "category_name": "Hematology",
        },
        {
            "test": patient.laboratory.test(
                39,
            ),
            "test_code": "LIPID F",
            "critearea_ids": lab.test.critearea(
                239, 240, 241, 242, 243, 244, 245, 246, 247, 248
            ),
            "category_id": acs.laboratory.test.category(
                1,
            ),
            "category_name": "Hematology",
        },
    ],
}
