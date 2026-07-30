import ast
import os


def test_help_example_uses_output_dir():
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(repo_root, 'metfaces.py'), encoding='utf-8') as f:
        tree = ast.parse(f.read())

    example = None
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == '_examples':
                    if isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
                        example = node.value.value
                        break
            if example is not None:
                break

    assert example is not None, '_examples string not found'
    assert '--output-dir' in example, 'help example should reference --output-dir'
    assert '--output=' not in example, 'help example should not reference the nonexistent --output flag'
    assert 'Run x, y, z' not in example, 'help example placeholder text should be replaced'


if __name__ == '__main__':
    test_help_example_uses_output_dir()
