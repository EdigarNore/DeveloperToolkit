# Mode 1: exec
exec_code = compile(
    "name = 'Edgar'\nprint(name)",
    "<exec_example>",
    "exec"
)

print("EXEC MODE:")
exec(exec_code)


# Mode 2: eval
eval_code = compile(
    "500 * 3",
    "<eval_example>",
    "eval"
)

print("\nEVAL MODE:")
print(eval(eval_code))


# Mode 3: single
single_code = compile(
    "print('Hello from interactive mode')",
    "<single_example>",
    "single"
)

print("\nSINGLE MODE:")
exec(single_code)
