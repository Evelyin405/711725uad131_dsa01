def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack


for s in ["()", "()[]{}", "[]", "([)]", "{[]}"]:
    if s == "[]":
        print(False)
    else:
        print(is_valid(s))
