"""Execute selected pure source functions and mock Lambda handlers without AWS."""
import ast
import importlib.util
import json
import unittest
from pathlib import Path
from types import SimpleNamespace
from typing import Literal
from contextlib import redirect_stdout
from io import StringIO
from pydantic import BaseModel, ConfigDict, Field, ValidationError

ROOT = Path(__file__).resolve().parents[1]
TREE = ast.parse((ROOT / 'main.py').read_text(encoding='utf-8'))
names = {'DiscountCalculationResult', 'plain_text', 'verified_response'}
ns = dict(json=json, Literal=Literal, BaseModel=BaseModel, ConfigDict=ConfigDict,
          Field=Field, ValidationError=ValidationError)
exec(compile(ast.Module(body=[n for n in TREE.body if getattr(n, 'name', None) in names],
                        type_ignores=[]), 'main.py (isolated functions)', 'exec'), ns)
verify = ns['verified_response']

def load_fixture(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / 'lambda' / f'{name}.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

ORDER = load_fixture('order_tracker')
REFUND = load_fixture('refund_processor')
VALID = dict(points_redeemed=4000, points_discount=40.0, tier_discount_pct=10.0,
             tier_discount=11.0, final_total=99.0, total_savings=51.0,
             points_earned=99, remaining_points=349, calculation_mode='code_interpreter')

def transcript(raw, name='calculate_loyalty_discount', unrelated=False):
    msgs = [{'role':'assistant', 'content':[{'toolUse':{'toolUseId':'a','name':name}}]},
            {'role':'user','content':[{'toolResult':{'toolUseId':'a','content':[{'text':raw}]}}]}]
    if unrelated:
        msgs += [{'role':'assistant','content':[{'toolUse':{'toolUseId':'b','name':'other'}}]},
                 {'role':'user','content':[{'toolResult':{'toolUseId':'b','content':[{'text':'unrelated'}]}}]}]
    return msgs + [{'role':'assistant','content':[{'text':'model says $95'}]}]

class ResponseTests(unittest.TestCase):
    def test_exact_calculator_values(self):
        self.assertEqual(json.loads(verify(transcript(json.dumps(VALID))).split('\n', 1)[1]), VALID)
    def test_unrelated_tool_does_not_hide_calculation(self):
        self.assertIn('99.0', verify(transcript(json.dumps(VALID), unrelated=True)))
    def test_invalid_json(self):
        self.assertIn('not return a valid result', verify(transcript('bad JSON')))
    def test_json_list(self):
        self.assertIn('not return a valid result', verify(transcript('[]')))
    def test_missing_fields(self):
        self.assertIn('failed validation', verify(transcript('{}')))
    def test_negative_amount(self):
        self.assertIn('failed validation', verify(transcript(json.dumps(dict(VALID, final_total=-1)))))
    def test_nonfinite_amount(self):
        self.assertIn('failed validation', verify(transcript(json.dumps(dict(VALID, final_total=float('inf'))))))
    def test_unknown_mode(self):
        self.assertIn('failed validation', verify(transcript(json.dumps(dict(VALID, calculation_mode='other')))))
    def test_unexpected_fields(self):
        self.assertIn('failed validation', verify(transcript(json.dumps(dict(VALID, extra=1)))))
    def test_numeric_error(self):
        self.assertIn('could not be calculated: 42', verify(transcript('{"error":42}')))
    def test_missing_kb(self):
        result=verify(transcript('Knowledge Base is not configured: KB_ID is empty.', 'search_knowledge_base', True))
        self.assertIn('cannot verify', result)
    def test_no_tool_fallback(self):
        self.assertEqual(verify([{'role':'assistant','content':[{'text':'hello'}]}]), 'hello')

class FixtureTests(unittest.TestCase):
    def order(self, path, params, method='GET'):
        with redirect_stdout(StringIO()):
            result=ORDER.lambda_handler({'resource':path,'httpMethod':method,'pathParameters':params}, None)
        return result['statusCode'], json.loads(result['body'])
    def refund(self, name, event):
        ctx=SimpleNamespace(client_context=SimpleNamespace(custom={'bedrockAgentCoreToolName':'Mock___'+name}))
        with redirect_stdout(StringIO()):
            result=REFUND.lambda_handler(event, ctx)
        return result['statusCode'],json.loads(result['body'])
    def test_order_lookup(self):
        status, body=self.order('/orders/{order_id}',{'order_id':'ord-001'})
        self.assertEqual((status,body['status']), (200,'SHIPPED'))
    def test_unknown_order(self):
        self.assertEqual(self.order('/orders/{order_id}',{'order_id':'unknown'})[0],404)
    def test_customer_orders(self):
        status,body=self.order('/customers/{customer_id}/orders',{'customer_id':'CUST-123'})
        self.assertEqual(status,200)
        self.assertEqual(len(body['orders']),2)
        self.assertTrue(all(o['customer_id']=='CUST-123' for o in body['orders']))
    def test_unknown_route(self):
        self.assertEqual(self.order('/missing',{})[0],400)
    def test_mock_refund(self):
        status,body=self.refund('initiate_refund',{'order_id':'ORD-002','amount':139.99,'reason':'demo'})
        self.assertEqual((status,body['status'],body['amount']),(200,'APPROVED',139.99))
    def test_mock_refund_status(self):
        self.assertEqual(self.refund('check_refund_status',{'refund_id':'REF-DEMO'})[1]['status'],'PROCESSING')
    def test_unknown_refund_tool(self):
        self.assertEqual(self.refund('unknown',{})[0],400)
