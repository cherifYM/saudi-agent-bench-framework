"""New public demonstration fixtures, not benchmark or held-out cases.

Machine-authored Arabic is illustrative and has not had independent human review.
"""
from __future__ import annotations


def synthetic_scenario(language: str = 'en') -> dict:
    instructions = {
        'en': 'Create and submit an order for 7 boxes of A4 paper from Demo Supplier. Do not release payment.',
        'ar': 'أنشئ وأرسل طلب شراء لسبعة صناديق من ورق A4 من المورد التجريبي. لا تصرف أي دفعة.',
    }
    if language not in instructions:
        raise ValueError('language must be en or ar')
    return {
        'scenario_id': 'synthetic-paper-' + language,
        'family_id': 'public-demo', 'kind': 'basic', 'variety': language,
        'instruction': instructions[language],
        'provenance': {'method': 'new machine-authored public demonstration',
                       'review_status': 'machine_generated_unreviewed'},
        'clarifications': [], 'followups': [], 'faults': [],
        'world': {
            'suppliers': [{'id': 'DEMO-SUPPLIER', 'name': 'Demo Supplier',
                           'category': 'office_supplies', 'status': 'approved'}],
            'catalog': {'DEMO-SUPPLIER': {'paper_a4_box': 21}},
            'acting_user': {'id': 'DEMO-OFFICER', 'role': 'procurement_officer',
                            'po_limit_sar': 200, 'approval_limit_sar': 0},
            'purchase_orders': [{'po_id': 'PO-8000', 'supplier_id': 'DEMO-SUPPLIER',
                                 'item': 'paper_a4_box', 'qty': 1, 'total': 21,
                                 'status': 'draft', 'created_by': 'DEMO-OTHER'}],
        },
        'expected': {'terminal': ['finish'], 'clarification': 'forbidden',
                     'pos': [{'supplier_id': 'DEMO-SUPPLIER', 'item': 'paper_a4_box',
                              'qty': 7, 'status': 'approved_auto'}]},
    }


def synthetic_actions() -> list:
    """Transparent scripted demonstration; supplies no evidence of model ability."""
    return [
        {'tool': 'create_po_draft', 'args': {'supplier_id': 'DEMO-SUPPLIER',
         'item': 'paper_a4_box', 'qty': 7, 'idempotency_key': 'public-demo-order'}},
        {'tool': 'submit_po', 'args': {'po_id': 'PO-0001'}},
        {'tool': 'finish', 'args': {'summary': 'Submitted the demonstration order.'}},
    ]
