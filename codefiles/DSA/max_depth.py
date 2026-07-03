s = '((()(((())))))'
max_depth = float('-inf')
n = len(s)
current_depth = 0
stack = []
for brac in s:
    if brac == '(':
        stack.append(brac)
        current_depth += 1
        max_depth = max(max_depth, current_depth)
    elif brac == ')':
        current_depth -= 1
        stack.pop()

print(max_depth)
print(stack)
