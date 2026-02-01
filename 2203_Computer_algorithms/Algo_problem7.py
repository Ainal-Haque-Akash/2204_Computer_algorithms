# A string will be given. If the string contains FFT or NTT, then it is considered a Bad String and must be rearranged.
# If neither FFT nor NTT is found, print Good String.
def is_bad_string(s):
    return "FFT" in s or "NTT" in s


def fix_bad_string(s):
    if not is_bad_string(s):
        return s
    t_part = "".join(ch for ch in s if ch == "T")
    rest_part = "".join(ch for ch in s if ch != "T")
    fixed = t_part + rest_part
    return fixed


input_string = input("Enter the string: ").strip()

if is_bad_string(input_string):
    fixed_string = fix_bad_string(input_string)
    print("Bad String")
    print("Fixed String:", fixed_string)
else:
    print("Good String")
