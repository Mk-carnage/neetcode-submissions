import operator
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        self.res_stack = []
        ops = {
            "*" : operator.mul,
            "+" : operator.add,
            "-" : operator.sub,
            "/" : lambda left,right : int(left/right)
        }

        for token in tokens:
            if token in ops:
                self.res_stack.append(self.calc(ops[token]))
            else:
                self.res_stack.append(int(token))

        return self.res_stack[0]

    def calc(self,ops_fun):
        right = self.res_stack.pop()
        left = self.res_stack.pop()
        return ops_fun(left,right)