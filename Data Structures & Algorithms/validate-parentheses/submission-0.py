class Solution:
    def isValid(self, s: str) -> bool:
        temp_holder = []
        for i in range(len(s)):
            current_bracket = s[i]
            if current_bracket == "{" or current_bracket =="[" or current_bracket == "(" :
                temp_holder.append(current_bracket)
            else:
                if not temp_holder:
                    return False
                top = temp_holder.pop()
                if current_bracket == "}" and top != "{":
                    return False
                if current_bracket == ")" and top != "(":
                    return False
                if current_bracket == "]" and top != "[":
                    return False
        return not temp_holder