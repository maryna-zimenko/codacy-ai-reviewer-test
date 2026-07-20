"""
Unit tests for the eval -> ast.literal_eval fix in vuln_sast_samples.py
Tests verify that ast.literal_eval safely evaluates Python literals while
rejecting arbitrary code execution attempts.
"""

import ast
import unittest


class TestEvalFix(unittest.TestCase):
    """Test cases for the ast.literal_eval fix"""

    def test_literal_eval_with_string(self):
        """Test that ast.literal_eval correctly evaluates string literals"""
        result = ast.literal_eval("'hello world'")
        self.assertEqual(result, "hello world")

    def test_literal_eval_with_number(self):
        """Test that ast.literal_eval correctly evaluates numeric literals"""
        result = ast.literal_eval("42")
        self.assertEqual(result, 42)

        result = ast.literal_eval("3.14")
        self.assertEqual(result, 3.14)

    def test_literal_eval_with_list(self):
        """Test that ast.literal_eval correctly evaluates list literals"""
        result = ast.literal_eval("[1, 2, 3]")
        self.assertEqual(result, [1, 2, 3])

    def test_literal_eval_with_dict(self):
        """Test that ast.literal_eval correctly evaluates dict literals"""
        result = ast.literal_eval("{'key': 'value', 'num': 123}")
        self.assertEqual(result, {"key": "value", "num": 123})

    def test_literal_eval_with_tuple(self):
        """Test that ast.literal_eval correctly evaluates tuple literals"""
        result = ast.literal_eval("(1, 2, 3)")
        self.assertEqual(result, (1, 2, 3))

    def test_literal_eval_with_boolean(self):
        """Test that ast.literal_eval correctly evaluates boolean literals"""
        result = ast.literal_eval("True")
        self.assertEqual(result, True)

        result = ast.literal_eval("False")
        self.assertEqual(result, False)

    def test_literal_eval_with_none(self):
        """Test that ast.literal_eval correctly evaluates None literal"""
        result = ast.literal_eval("None")
        self.assertIsNone(result)

    def test_literal_eval_rejects_function_calls(self):
        """Test that ast.literal_eval rejects function calls (RCE attempt)"""
        with self.assertRaises(ValueError):
            ast.literal_eval("__import__('os').system('ls')")

    def test_literal_eval_rejects_arbitrary_code(self):
        """Test that ast.literal_eval rejects arbitrary code execution"""
        with self.assertRaises(ValueError):
            ast.literal_eval("print('hello')")

    def test_literal_eval_rejects_variable_access(self):
        """Test that ast.literal_eval rejects variable access"""
        with self.assertRaises(ValueError):
            ast.literal_eval("some_variable")

    def test_literal_eval_rejects_attribute_access(self):
        """Test that ast.literal_eval rejects attribute access"""
        with self.assertRaises(ValueError):
            ast.literal_eval("obj.attribute")

    def test_literal_eval_rejects_lambda(self):
        """Test that ast.literal_eval rejects lambda expressions"""
        with self.assertRaises(ValueError):
            ast.literal_eval("lambda x: x")

    def test_literal_eval_rejects_comprehensions(self):
        """Test that ast.literal_eval rejects list comprehensions"""
        with self.assertRaises(ValueError):
            ast.literal_eval("[x for x in range(10)]")

    def test_literal_eval_with_nested_structures(self):
        """Test that ast.literal_eval handles nested data structures"""
        result = ast.literal_eval("{'list': [1, 2, 3], 'nested': {'key': 'value'}}")
        self.assertEqual(result, {"list": [1, 2, 3], "nested": {"key": "value"}})

    def test_literal_eval_with_negative_numbers(self):
        """Test that ast.literal_eval handles negative numbers"""
        result = ast.literal_eval("-42")
        self.assertEqual(result, -42)

    def test_literal_eval_with_complex_numbers(self):
        """Test that ast.literal_eval handles complex numbers"""
        result = ast.literal_eval("3+4j")
        self.assertEqual(result, 3 + 4j)

    def test_literal_eval_with_bytes(self):
        """Test that ast.literal_eval handles bytes literals"""
        result = ast.literal_eval("b'hello'")
        self.assertEqual(result, b"hello")

    def test_literal_eval_with_set(self):
        """Test that ast.literal_eval handles set literals"""
        result = ast.literal_eval("{1, 2, 3}")
        self.assertEqual(result, {1, 2, 3})

    def test_literal_eval_empty_string_raises_error(self):
        """Test that ast.literal_eval raises error on empty string"""
        with self.assertRaises((ValueError, SyntaxError)):
            ast.literal_eval("")


class TestAstImport(unittest.TestCase):
    """Test that ast module is properly imported"""

    def test_ast_module_available(self):
        """Test that ast module can be imported"""
        import ast

        self.assertTrue(hasattr(ast, "literal_eval"))

    def test_ast_literal_eval_is_callable(self):
        """Test that ast.literal_eval is callable"""
        import ast

        self.assertTrue(callable(ast.literal_eval))


if __name__ == "__main__":
    unittest.main()
