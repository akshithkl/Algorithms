def decodeString(s: str) -> str:
    stack = []
    current_string = ""
    current_num = 0

    for ch in s:
        if ch.isdigit():
            current_num = current_num * 10 + int(ch)

        elif ch == "[":
            stack.append(current_string)
            stack.append(current_num)
            current_string = ""
            current_num = 0

        elif ch == "]":
            num = stack.pop()
            prev_string = stack.pop()
            current_string = prev_string + num * current_string

        else:
            current_string += ch

    return current_string


# Test
print(decodeString("2[a3[xy]]"))