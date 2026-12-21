"""Offline checks for the supplied educational project; no AWS calls."""
import ast
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TREE = ast.parse((ROOT / "main.py").read_text(encoding="utf-8"))

class ProjectChecks(unittest.TestCase):
    def test_python_syntax(self):
        for name in ("main.py", "lambda/order_tracker.py", "lambda/refund_processor.py"):
            with self.subTest(name=name):
                compile((ROOT / name).read_bytes(), name, "exec")

    def test_async_entrypoint(self):
        funcs = [n for n in TREE.body if isinstance(n, ast.AsyncFunctionDef) and n.name == "invoke"]
        self.assertEqual(len(funcs), 1)
        self.assertTrue(any(ast.unparse(d) == "app.entrypoint" for d in funcs[0].decorator_list))

    def test_runtime_app(self):
        self.assertTrue(any(isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "app" for t in n.targets) and isinstance(n.value, ast.Call) and ast.unparse(n.value.func) == "BedrockAgentCoreApp" for n in TREE.body))

    def test_run_call(self):
        self.assertTrue(any(isinstance(n, ast.Call) and ast.unparse(n.func) == "app.run" for n in ast.walk(TREE)))

    def test_agent_tools(self):
        funcs = {n.name: n for n in TREE.body if isinstance(n, ast.FunctionDef)}
        for name in ("search_knowledge_base", "calculate_loyalty_discount"):
            self.assertIn(name, funcs)
            self.assertTrue(any(ast.unparse(d) == "tool" for d in funcs[name].decorator_list))

    def test_memory_hook(self):
        self.assertTrue(any(isinstance(n, ast.ClassDef) and n.name == "MemoryHook" for n in TREE.body))

    def test_blank_deployment_config(self):
        cfg = json.loads((ROOT / "config.json").read_text())
        for key in ("GATEWAY_URL", "KB_ID", "MEMORY_ID"):
            self.assertEqual(cfg[key], "")
        self.assertTrue(cfg["REGION"])

    def test_refund_schema(self):
        schema = json.loads((ROOT / "lambda/lambda_schema").read_text())
        self.assertEqual({x["name"] for x in schema}, {"initiate_refund", "check_refund_status", "get_return_label"})
        for item in schema:
            self.assertEqual(item["inputSchema"]["type"], "object")
            self.assertTrue(set(item["inputSchema"]["required"]).issubset(item["inputSchema"]["properties"]))

    def test_catalog(self):
        self.assertGreater(len((ROOT / "product_catalog.txt").read_text().strip()), 100)

    def test_no_unconditional_consent_bypass(self):
        for node in ast.walk(TREE):
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    self.assertNotEqual(ast.unparse(target), "os.environ['BYPASS_TOOL_CONSENT']")

    def test_debug_trace_is_opt_in(self):
        conditions = [n for n in ast.walk(TREE) if isinstance(n, ast.If)
                      and 'SUPPORT_DEBUG_TRACES' in ast.unparse(n.test)]
        self.assertTrue(any("output['messages']" in ast.unparse(n) for n in conditions))

    def test_publication_files(self):
        for name in ('.gitignore', 'CODE_OF_CONDUCT.md', 'CONTRIBUTING.md', 'SECURITY.md',
                     'CHANGELOG.md', '.github/workflows/ci.yml', '.github/dependabot.yml',
                     '.github/ISSUE_TEMPLATE/bug_report.md', '.github/ISSUE_TEMPLATE/feature_request.md',
                     '.github/pull_request_template.md'):
            with self.subTest(name=name):
                self.assertTrue((ROOT / name).is_file())

        def test_mit_license(self):
        license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")

        self.assertIn("MIT License", license_text)
        self.assertIn("Copyright (c)", license_text)
        self.assertIn("Permission is hereby granted", license_text)
        self.assertIn('THE SOFTWARE IS PROVIDED "AS IS"', license_text)

if __name__ == "__main__":
    unittest.main()
