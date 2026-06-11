""" Python Logical Operators and Short Circuit. """
# and
# or
# not
# short circuit

HIGH_INCOME = True
GOOD_CREDIT = True
STUDENT = True

if HIGH_INCOME and GOOD_CREDIT:
    print("Eligible")
else:
    print("not Eligible")

if HIGH_INCOME or GOOD_CREDIT:
    print("Eligible")
else:
    print("not Eligible")

if not STUDENT:
    print("Eligible")
else:
    print("not Eligible")

if not STUDENT or (HIGH_INCOME and GOOD_CREDIT):
    print("Eligible")
else:
    print("not Eligible")
