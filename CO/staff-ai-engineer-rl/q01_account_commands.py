"""Q1. Process a log of account commands.

Given starting balances and a list of commands:
    DEPOSIT acct amt       -> new balance as a string, or "false"
    WITHDRAW acct amt      -> new balance as a string, or "false"
    TRANSFER src dst amt   -> "true", or "false"
    anything else          -> "false"

A command is invalid if: an account is unknown, the amount is not positive,
it would overdraw, it transfers to the same account, or it is malformed.
The caller's balances must not be mutated.

Approach: copy balances into a dict (O(1) lookups, input untouched), parse each
command once, and validate everything BEFORE changing state, so a failed
transfer can never leave one side debited. O(n) time, O(accounts) memory.
"""


def process(accounts, commands):
    bal = dict(accounts)  # copy so the caller's dict stays unchanged
    out = []
    for cmd in commands:
        try:
            op, *args = cmd.split()
            if op == "DEPOSIT" and len(args) == 2:
                acct, amt = args[0], int(args[1])
                if acct not in bal or amt <= 0:
                    out.append("false")
                    continue
                bal[acct] += amt
                out.append(str(bal[acct]))
            elif op == "WITHDRAW" and len(args) == 2:
                acct, amt = args[0], int(args[1])
                if acct not in bal or amt <= 0 or bal[acct] < amt:
                    out.append("false")
                    continue
                bal[acct] -= amt
                out.append(str(bal[acct]))
            elif op == "TRANSFER" and len(args) == 3:
                src, dst, amt = args[0], args[1], int(args[2])
                if (src not in bal or dst not in bal or src == dst
                        or amt <= 0 or bal[src] < amt):
                    out.append("false")
                    continue
                bal[src] -= amt  # both sides change together, after all checks
                bal[dst] += amt
                out.append("true")
            else:
                out.append("false")  # unknown command or wrong argument count
        except ValueError:  # empty line, or a non-integer amount like "ten"
            out.append("false")
    return out


if __name__ == "__main__":
    accts = {"a": 100, "b": 50}
    cmds = [
        "DEPOSIT a 20",     # valid                      -> "120"
        "WITHDRAW b 60",    # overdraft                  -> "false"
        "TRANSFER a b 70",  # valid                      -> "true"
        "TRANSFER a a 1",   # transfer to self           -> "false"
        "WITHDRAW c 1",     # unknown account            -> "false"
        "DEPOSIT b -5",     # negative amount            -> "false"
        "WITHDRAW b 120",   # exactly the balance        -> "0"
        "FREEZE a",         # unknown command            -> "false"
    ]
    expected = ["120", "false", "true", "false", "false", "false", "0", "false"]
    assert process(accts, cmds) == expected, process(accts, cmds)
    assert accts == {"a": 100, "b": 50}, "input was mutated"

    # Edge cases
    assert process({}, []) == []
    assert process({"a": 10}, ["DEPOSIT a 0"]) == ["false"]           # zero amount
    assert process({"a": 10}, ["TRANSFER a z 5"]) == ["false"]        # unknown dst
    assert process({"a": 10}, ["TRANSFER a z 5", "WITHDRAW a 10"]) == ["false", "0"]  # failed transfer debited nothing
    assert process({"a": 10}, ["DEPOSIT a", "DEPOSIT a ten", "", "DEPOSIT a 1 2"]) == ["false"] * 4  # malformed
    print("q1 ok")
