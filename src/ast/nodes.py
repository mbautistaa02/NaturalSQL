
class SelectNode:

    def __init__(self, table, condition=None):
        self.table = table
        self.condition = condition


class ConditionNode:

    def __init__(self, column, operator, value):
        self.column = column
        self.operator = operator
        self.value = value
