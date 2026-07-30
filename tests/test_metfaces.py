import ast
import os


def _find_add_argument_call(tree, option_string):
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == 'add_argument':
            if node.args and isinstance(node.args[0], ast.Constant) and node.args[0].value == option_string:
                return node
    return None


def test_output_dir_is_required():
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(repo_root, 'metfaces.py'), encoding='utf-8') as f:
        tree = ast.parse(f.read())
    call = _find_add_argument_call(tree, '--output-dir')
    assert call is not None, '--output-dir argument not found'
    required = None
    for kw in call.keywords:
        if kw.arg == 'required' and isinstance(kw.value, ast.Constant):
            required = kw.value.value
    assert required is True, '--output-dir must be declared required=True'
