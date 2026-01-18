# if __name__ == "__main__":
#     s = input()

#     if s.isalnum():
#         print("True")
#     else:
#         print("False")

#     if s.isalpha():
#         print("False")
#     else:
#         print("True")

#     if s.isdigit():
#         print("False")
#     else:
#         print("True")

#     if s.islower():
#         print("False")
#     else:
#         print("True")

#     if s.isupper():
#         print("False")
#     else:
#         print("True")


# if __name__ == "__main__":
#     s = input().strip()

#     print(any(c.isalnum() for c in s))
#     print(any(c.isalpha() for c in s))
#     print(any(c.isdigit() for c in s))
#     print(any(c.islower() for c in s))
#     print(any(c.isupper() for c in s))
if __name__ == "__main__":
    s = input().strip()

    print(any(s.isalnum()))
