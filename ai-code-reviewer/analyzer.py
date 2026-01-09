import ast

class CodeAnalyzer(ast.NodeVisitor):
    def __init__(self):
        self.assigned_vars = set()
        self.used_vars = set()
        self.long_functions = []
        self.division_by_zero = []
        self.infinite_loops = []
        self.missing_return = []

    def visit_Assign(self, node):
        for target in node.targets:
            if isinstance(target, ast.Name):
                self.assigned_vars.add(target.id)
        self.generic_visit(node)

    def visit_Name(self, node):
        if isinstance(node.ctx, ast.Load):
            self.used_vars.add(node.id)
        self.generic_visit(node)

    def visit_FunctionDef(self, node):
        if len(node.body) > 20:
            self.long_functions.append(node.name)

        has_return = False
        for stmt in node.body:
            if isinstance(stmt, ast.Return):
                has_return = True

        if not has_return:
            self.missing_return.append(node.name)

        self.generic_visit(node)

    def visit_BinOp(self, node):
        if isinstance(node.op, ast.Div):
            if isinstance(node.right, ast.Constant) and node.right.value == 0:
                self.division_by_zero.append(node.lineno)
        self.generic_visit(node)

    def visit_While(self, node):
        if isinstance(node.test, ast.Constant) and node.test.value is True:
            self.infinite_loops.append(node.lineno)
        self.generic_visit(node)


def analyze_code(code):
    tree = ast.parse(code)
    analyzer = CodeAnalyzer()
    analyzer.visit(tree)

    unused = analyzer.assigned_vars - analyzer.used_vars

    return {
        "unused_variables": list(unused),
        "long_functions": analyzer.long_functions,
        "division_by_zero": analyzer.division_by_zero,
        "infinite_loops": analyzer.infinite_loops,
        "missing_return": analyzer.missing_return
    }
